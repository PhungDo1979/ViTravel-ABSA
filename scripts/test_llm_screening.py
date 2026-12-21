"""Offline tests. `python3 scripts/test_llm_screening.py` never calls a model API."""
import csv
import io
import json
import sys
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from unittest.mock import patch, MagicMock

from llm_screening import (binary_metrics, CODES, compare_pilots, decode, gpu_plan,
                           load_qwen, read_bundle, run_chunks, screen, summarize)
from validate_absa import CATEGORIES

ROOT = Path(__file__).resolve().parents[1]


def row(i):
    return dict(id=f"C{i:06}", text="PRIVATE SAMPLE", video="V1", destination="DALAT",
                dialect=[], reserved="IAA" if i == 2 else "")


class FakeEngine:
    def __init__(self):
        self.calls = 0

    def batch(self, rows, threshold):
        self.calls += len(rows)
        return [decode(r, .8, .95, [("M", "-"), ("M", "+")], False, False, False)
                if int(r["id"][1:]) % 2 == 0 else
                decode(r, .1, .99, [], False, False, False) for r in rows]


class ScreeningTest(unittest.TestCase):
    def test_auto_profiles(self):
        self.assertEqual(gpu_plan(78, True), ("Qwen/Qwen3-32B", "bf16", 16))
        self.assertEqual(gpu_plan(38, True), ("Qwen/Qwen3-32B", "nf4-double", 16))
        self.assertEqual(gpu_plan(78, False)[1], "nf4-double")
        self.assertEqual(gpu_plan(22, True)[0], "Qwen/Qwen3-14B")
        self.assertEqual(gpu_plan(14, False), ("Qwen/Qwen3-8B", "nf4-double", 8))
        self.assertEqual(gpu_plan(78, True, "Qwen/Qwen3-8B", 4), ("Qwen/Qwen3-8B", "nf4-double", 4))

    def test_loader_precision(self):
        torch, hf = MagicMock(), MagicMock()
        torch.cuda.is_bf16_supported.return_value = True
        with patch.dict(sys.modules, {"torch": torch, "transformers": hf}), patch("llm_screening.QwenScreen"):
            loader = hf.AutoModelForCausalLM.from_pretrained
            load_qwen({}, "Qwen/Qwen3-32B", "bf16")
            self.assertNotIn("quantization_config", loader.call_args.kwargs)
            self.assertIs(loader.call_args.kwargs["dtype"], torch.bfloat16)
            load_qwen({}, "Qwen/Qwen3-32B", "nf4-double")
            self.assertTrue(hf.BitsAndBytesConfig.call_args.kwargs["load_in_4bit"])
            self.assertIn("quantization_config", loader.call_args.kwargs)

    def test_compare_same_protocol(self):
        base = dict(input_sha256="input", prompt_sha256="prompt", threshold=.5,
                    model="Qwen/Qwen3-32B", quantization="nf4-double")
        metrics = dict(majority={"J": .6}, by_destination={"CANTHO": {"recall": .9}}, key_count_mae=.4)
        with tempfile.TemporaryDirectory() as tmp:
            for i, changes in enumerate([{}, {"model": "Qwen/Qwen3-8B"}, {"input_sha256": "other"},
                                         {"prompt_sha256": "other"}, {"threshold": .3}]):
                folder = Path(tmp) / str(i)
                folder.mkdir()
                with zipfile.ZipFile(folder / "pilot.zip", "w") as z:
                    z.writestr("run.json", json.dumps({"config": dict(base, **changes)}))
                    z.writestr("pilot_metrics.json", json.dumps(metrics))
            self.assertEqual([r["run_id"] for r in compare_pilots(tmp, base)], ["0", "1"])

    def test_schema_and_metrics(self):
        self.assertEqual(set(CODES.values()), CATEGORIES)
        pred = FakeEngine().batch([row(i) for i in range(4)], .5)
        y = {r["comment_id"]: int(i < 2) for i, r in enumerate(pred)}
        stats = binary_metrics(pred, y)
        self.assertEqual([stats[k] for k in ["tp", "fp", "tn", "fn", "J"]], [1, 1, 1, 1, 0])
        matrix, totals = summarize(pred, ["DALAT", "HALONG"])
        self.assertEqual(len(matrix), 36)
        price = next(x for x in matrix if x["category"] == "PRICE")
        self.assertEqual([price[k] for k in ("all_comments", "available_comments",
                                              "available_aspects", "negative")], [2, 1, 2, 1])
        self.assertEqual(totals[1]["travel_aspects"], 2)
        self.assertEqual(totals[-1]["comments"], 0)

    def test_checkpoint_resume(self):
        items = [row(i) for i in range(7)]
        engine = FakeEngine()
        with tempfile.TemporaryDirectory() as tmp, patch.dict(sys.modules, {"tqdm.auto": MagicMock()}):
            folder = Path(tmp)
            x = run_chunks(items, engine, folder, .5, 2, 4)
            y = run_chunks(items[::-1], engine, folder, .5, 1, 4)
            self.assertEqual(x, y)
            self.assertEqual(engine.calls, 7)
            (folder / "000004.json").write_text("broken")
            self.assertEqual(run_chunks(items, engine, folder, .5, 3, 4), x)
            self.assertEqual(engine.calls, 10)

    def test_notebook(self):
        notebook = json.loads((ROOT / "notebooks/ViTravel_LLM_Screening.ipynb").read_text())
        for cell in notebook["cells"]:
            if cell["cell_type"] == "code":
                self.assertFalse(cell["outputs"])
                compile("".join(cell["source"]).replace("%pip", "#pip"), "cell", "exec")

    @unittest.skipUnless((ROOT / "clean/llm_screening/vitravel_input.json.gz").exists(),
                         "Chưa tạo gói dữ liệu riêng")
    def test_full_private_snapshot(self):
        data, fingerprint = read_bundle(ROOT / "clean/llm_screening/vitravel_input.json.gz")
        n = len(data["train"])
        self.assertEqual(len(data["pilot"]), 284)
        train_ids = {r["id"] for r in data["train"]}
        for name in ["test", "dev", "diag_context", "diag_dialect", "human_perf"]:
            with (ROOT / f"meta/split/{name}.csv").open(encoding="utf-8-sig") as f:
                self.assertFalse({x["comment_id"] for x in csv.DictReader(f)} & train_ids)
        with tempfile.TemporaryDirectory() as tmp, patch.dict(sys.modules, {"tqdm.auto": MagicMock()}), \
                redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            config = dict(input_sha256=fingerprint, threshold=.5)
            fake = FakeEngine()
            pilot = screen(data, fake, config, tmp, 8, "PILOT")
            self.assertEqual(fake.calls, 284)
            with zipfile.ZipFile(pilot) as z:
                self.assertNotIn("train.jsonl", z.namelist())
            archive = screen(data, fake, config, tmp, 16, "FULL")
            self.assertEqual(fake.calls, 284 + n)
            with zipfile.ZipFile(archive) as z:
                self.assertIsNone(z.testzip())
                summary = list(csv.DictReader(io.StringIO(z.read("summary.csv").decode("utf-8-sig"))))
                self.assertEqual(sum(int(s["comments"]) for s in summary if s["scope"] == "available"),
                                 n - data["meta"]["reserved"])
                self.assertEqual(len(z.read("coverage.csv").splitlines()), 109)
                with z.open("train.jsonl") as f:
                    for line in f:
                        x = json.loads(line)
                        train_ids.remove(x["comment_id"])
                        self.assertFalse(set(x) & {"text", "title", "description", "reference"})
                self.assertFalse(train_ids)


if __name__ == "__main__":
    unittest.main()
