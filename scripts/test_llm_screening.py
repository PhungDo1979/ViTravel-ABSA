"""Offline train-filter tests, no GPU or network needed: python3 scripts/test_llm_screening.py"""
import csv
import io
import json
import math
import re
import sys
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import MagicMock, patch

import build_screening_notebook as nb
import llm_screening as L

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "clean/llm_screening/vitravel_input.json.gz"
ENV = dict(gpu="test", torch="0", transformers="0", accelerate="0", bitsandbytes="0")


def fake_p(cid, shift=0.):
    return 1 / (1 + math.exp(-(int(L.digest(cid.encode())[:8], 16) / 2**32 * 12 - 6 + shift)))


class FakeScorer:
    """Stands in for a real model. Scores depend only on the ID; counts scored reads."""
    def __init__(self, shift=0.):
        self.n, self.shift = 0, shift

    def score(self, rows, arm):
        self.n += len(rows)
        return {r["id"]: [fake_p(r["id"], self.shift), 1.] for r in rows}

    def self_check(self, rows):
        return 0.


def fake_pilot(path, points, dest=None):
    """points = [(label, logit)]"""
    rows = [dict(comment_id=f"C{i:06}", destination=(dest or {}).get(i, "DALAT"), reference=y,
                 scores={f"v3{c}": dict(p_has=1 / (1 + math.exp(-x)), binary_mass=1.) for c in ("_text", "_context")}) for i, (y, x) in enumerate(points)]
    L.write_zip(path, {"predictions.jsonl": L.to_jsonl(rows), "run.json": "{}"})
    return path


def quiet(f, *a, **k):
    with redirect_stdout(io.StringIO()) as o:
        return f(*a, **k), o.getvalue()


class FilterTest(unittest.TestCase):
    def test_single_version(self):
        """The notebook, the prompt in the doc and the code must match."""
        self.assertEqual(nb.OUT.read_text(encoding="utf-8"), nb.build_notebook(), "Re-run scripts/build_screening_notebook.py")
        doc = (ROOT / "docs/BO_LOC_TRAIN.md").read_text(encoding="utf-8")
        self.assertEqual(re.search(r"```text\n(Bình luận c.*?)\n```", doc, re.S)[1], L.PROMPTS["v3"])
        for repo, rev in L.MODELS.values():
            self.assertIn(repo, doc)
            self.assertIn(rev[:8], doc)
        for c in json.loads(nb.OUT.read_text(encoding="utf-8"))["cells"]:
            if c["cell_type"] == "code":
                self.assertFalse(c["outputs"])
                compile("".join(c["source"]).replace("%pip", "#pip"), "cell", "exec")

    def test_measured_numbers(self):
        candidates, base = L.select_config([ROOT / "pilot_v2.zip"])
        self.assertAlmostEqual(base["auc"], .8906, 4)
        t = {k: 1 / (1 + math.exp(-v)) for k, v in base["thresholds"].items()}
        self.assertAlmostEqual(t["OTHER"], .0230, 4)
        self.assertAlmostEqual(t["CANTHO"], .0110, 4)

    def test_selection_rule(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            base = [(1, 5 + i / 100) for i in range(100)] + [(0, -5 - i / 100) for i in range(100)]
            tied = fake_pilot(d / "tied.zip", base)
            # an AUC gap below 0.01 is decided by precision, whatever the order
            worse = fake_pilot(d / "worse.zip", base[:100] + [(0, 5.155)] * 5 + base[105:])
            for g in ([tied, worse], [worse, tied]):
                candidates, winner = L.select_config(g)
                self.assertLess(abs(candidates[0]["auc"] - candidates[1]["auc"]), .01)
                self.assertEqual(winner["model"], "tied")
            # missing 3 Can Tho positives fails, missing 2 passes
            for count, ok in ((2, True), (3, False)):
                g = fake_pilot(d / "ct.zip", base, {i: "CANTHO" for i in range(count)})
                self.assertEqual(L.select_config([g])[1] is not None, ok)
            self.assertIsNone(L.select_config([tied], min_auc=1.)[1])

    def test_read_labels(self):
        from openpyxl import Workbook
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "p.xlsx"
            wb = Workbook()
            for r in (["notes"], ["STT", "label", "comment_id"], [1, None, "A"], [2, None, "B"], [3, None, "C"]):
                wb.active.append(r)
            wb.save(path)
            with self.assertRaisesRegex(ValueError, "3/3 .*3 ô label trống, 0 ô sai giá trị, 0 ID thiếu"):
                L.read_labels(path, ["A", "B", "C"])
            wb.active["B3"] = "1"
            wb.active["B4"] = 0
            wb.active.append([4, 2, "D"])
            wb.save(path)
            self.assertEqual(L.read_labels(path, ["B", "A"]).tolist(), [False, True])
            with self.assertRaisesRegex(ValueError, "3/5 .*1 ô label trống, 1 ô sai giá trị, 1 ID thiếu"):
                L.read_labels(path, ["A", "B", "C", "D", "E"])

    @unittest.skipUnless(BUNDLE.exists(), "Private bundle not built")
    def test_full_pipeline(self):
        """Pilot, lock, scan, interruption and resume on the real bundle with a fake scorer."""
        data, sha = L.read_bundle(BUNDLE)
        train = {r["id"] for r in data["train"]}
        with (ROOT / "meta/split/videos_split.csv").open(encoding="utf-8-sig") as f:
            in_train = {x["video_id"] for x in csv.DictReader(f) if x["split"] == "train"}
        still_train = {r["id"] for r in data["train"] if r["video"] in in_train}    # V230 and V234 moved to dev after the scan (S16)
        for name in ("test", "dev", "diag_context", "diag_dialect", "human_perf"):
            with (ROOT / f"meta/split/{name}.csv").open(encoding="utf-8-sig") as f:
                self.assertFalse({x["comment_id"] for x in csv.DictReader(f)} & still_train)
        phase1, phase2 = L.split_phases(data["train"])
        self.assertEqual((len(phase1), len(phase1) + len(phase2)), (27438, len(train)))
        self.assertEqual(sum(bool(r["reserved"]) for r in phase1), 960)
        with tempfile.TemporaryDirectory() as d, patch.dict(sys.modules, {"tqdm": MagicMock(), "tqdm.auto": MagicMock()}), \
                patch.object(L, "get_environment", lambda: ENV):
            d, scorer = Path(d), FakeScorer()
            quiet(L.run_pilot, "qwen3-32b", data, sha, d, load=lambda *a: scorer)
            with self.assertRaisesRegex(ValueError, "No configuration passes"):      # fake scores are random, so they must be rejected
                quiet(L.lock_config, d)
            k = dict(model="qwen3-32b", prompt="v3", thresholds=dict(CANTHO=-4., OTHER=-3.), metrics=dict(recall=.87, fpr=.25))
            quiet(L.verify_pilot, scorer, data, k, d)
            with self.assertRaisesRegex(ValueError, "does not reproduce"):
                quiet(L.verify_pilot, FakeScorer(1.5), data, k, d)
            scorer.n = 0
            z, _ = quiet(L.scan_train, scorer, data, k, d, False)
            self.assertEqual(scorer.n, 2 * 27438)
            sorted((d / "chunks").rglob("*.json"))[3].write_text("broken")
            scorer.n = 0
            z, _ = quiet(L.scan_train, scorer, data, k, d)
            self.assertEqual(scorer.n, 2 * len(phase2) + 256)                             # only phase 2 and the broken chunk
            with zipfile.ZipFile(z) as g:
                b = g.read("train_scores.jsonl")
                rows = [json.loads(x) for x in b.splitlines()]
                self.assertEqual(json.loads(g.read("checks.json"))["train_scores_sha256"], L.digest(b))
            self.assertEqual(sorted(r["comment_id"] for r in rows), sorted(train))
            self.assertFalse(set(rows[0]) & {"text", "title", "description", "reference"})
            self.assertAlmostEqual(rows[0]["score"], L.logit(fake_p(rows[0]["comment_id"])), 6)

    def test_lock_once(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            base = [(1, 5 + i / 100) for i in range(100)] + [(0, -5 - i / 100) for i in range(100)]
            fake_pilot(d / "pilot/qwen3-32b.zip", base)
            with zipfile.ZipFile(d / "pilot/qwen3-32b.zip") as z:
                pred = z.read("predictions.jsonl")
            chay = dict(model="qwen3-32b", repo="r", revision="v", weights="nf4", dtype="bf16", bundle_sha256="g", environment=ENV, prompt_sha256=dict(v3="x"))
            L.write_zip(d / "pilot/qwen3-32b.zip", {"predictions.jsonl": pred, "run.json": json.dumps(chay)})
            a, _ = quiet(L.lock_config, d)
            fake_pilot(d / "pilot/gemma-4-31b.zip", [(y, 2 * x) for y, x in base])
            b, o = quiet(L.lock_config, d)
            self.assertEqual(a, b)
            self.assertIn("Already locked", o)


class DrawSampleTest(unittest.TestCase):
    """Train sampling in scripts/forecast_aspects.py, shared by the simulation and the real draw."""

    def test_quotas_and_tier_fill(self):
        import numpy as np
        from forecast_aspects import draw_sample
        video, channel = np.repeat(np.arange(4), [400, 50, 30, 20]), np.array([0, 0, 1, 2])
        k = np.arange(500) % 10
        for tier in (np.where(k < 1, 2, np.where(k < 3, 1, 0)), np.where(k < 1, 2, 1)):      # three full tiers, then no high tier
            c = draw_sample(tier, video, channel, np.full(4, 150), np.array([180, 40, 60]), 200, np.random.default_rng(0))
            n = np.bincount(video[c], minlength=4)
            self.assertEqual(c.sum(), 200)
            self.assertEqual((c & (tier == 2)).sum(), 20)
            self.assertLessEqual(n[0], 150)
            self.assertLessEqual(n[0] + n[1], 180)
        self.assertEqual((c & (tier == 1)).sum(), 180)                                       # the middle tier fills the high tier's share
        c = draw_sample(np.zeros(500, int), video, channel, np.full(4, 150), np.array([100, 40, 60]), 200, np.random.default_rng(0))
        self.assertEqual(c.sum(), 150)                                                       # short when quotas run out, never above them


class LinearAttentionTest(unittest.TestCase):
    """SEA-LION layers: the GPU kernel reads one recurrent state per row, so a shared state of batch 1 is read out of bounds."""

    def test_shared_prefix_state_has_one_row_per_comment(self):
        try:
            import torch
            import transformers.models.qwen3_5.modeling_qwen3_5 as M
        except ImportError:
            self.skipTest("needs torch and transformers")
        torch.manual_seed(0)
        model = M.Qwen3_5ForCausalLM(M.Qwen3_5TextConfig(
            vocab_size=300, hidden_size=64, intermediate_size=128, num_hidden_layers=4, num_attention_heads=4, num_key_value_heads=2, head_dim=16,
            linear_num_key_heads=2, linear_num_value_heads=4, linear_key_head_dim=16, linear_value_head_dim=16,
            layer_types=["linear_attention"] * 3 + ["full_attention"],
            rope_parameters=dict(rope_type="default", rope_theta=1e4, partial_rotary_factor=.25, mrope_section=[1, 1, 0], mrope_interleaved=True))).eval()
        rows, original = [], M.torch_chunk_gated_delta_rule

        def strict(query, *a, initial_state=None, **kw):
            rows.append((len(query), None if initial_state is None else len(initial_state)))
            return original(query, *a, initial_state=initial_state, **kw)

        prefix, suffixes = torch.randint(0, 300, (50,)).tolist(), [torch.randint(0, 300, (n,)).tolist() for n in (3, 7, 20, 70)]
        scorer = L.Scorer(model, type("T", (), {"encode": lambda s, x, **kw: [int(x)]})(), {})
        with torch.inference_mode(), patch.object(M, "torch_chunk_gated_delta_rule", strict):
            scorer.cache = L.build_prefix_cache(model, prefix)
            rows.clear()
            batched = scorer.score_batch(suffixes) + scorer.score_batch(suffixes[:2])         # the second call must see an unchanged cache
            self.assertEqual(set(rows), {(4, 4), (2, 2)})
            for s, got in zip(suffixes + suffixes[:2], batched):
                single = scorer.read_logits(model(input_ids=torch.tensor([prefix + s]), use_cache=False, logits_to_keep=1).logits[:, -1])[0]
                self.assertAlmostEqual(got[0], single[0], 5)
                self.assertAlmostEqual(got[1], single[1], 5)


class DrawTrainTest(unittest.TestCase):
    """FILTER check and batch assignment in scripts/draw_train.py."""

    def test_metrics(self):
        import numpy as np
        import draw_train as D
        a, b = np.array([1, 1, 0, 0], bool), np.array([1, 0, 0, 0], bool)
        self.assertAlmostEqual(D.kappa(a, b), .5)
        self.assertAlmostEqual(D.wilson(8, 10)[0], .4902, 3)
        self.assertAlmostEqual(D.wilson(8, 10)[1], .9433, 3)
        # A: 1 of 2 found, weight 100/10; B: 4 of 4 found, weight 10/10
        self.assertAlmostEqual(D.pooled_recall(dict(A=[1, 0, 1, 8], B=[4, 0, 0, 6]), dict(A=100, B=10)), 14 / 24)
        self.assertEqual([D.decide(x) for x in (.85, .849, .75, .749)], ["pass", "lower", "lower", "fail"])

    def test_batches_are_even(self):
        import numpy as np
        import draw_train as D
        t = np.repeat([0, 1, 2], [1400, 171, 175])
        part = D.spread(t, np.random.default_rng(0), 5)
        for g in (t == 0, t == 1, t == 2, t >= 0):
            n = np.bincount(part[g], minlength=5)
            self.assertLessEqual(n.max() - n.min(), 1)

    def test_annotators_must_be_complete(self):
        import draw_train as D
        with tempfile.TemporaryDirectory() as d:
            def export(name, marks):
                path = Path(d) / name
                path.write_text(json.dumps([dict(data=dict(comment_id=i), annotations=[dict(completed_by=1, result=[
                    dict(from_name="co_khia_canh", value=dict(choices=[x]))])]) for i, x in marks.items()]), encoding="utf-8")
                return path
            a, b = export("a.json", {"C1": D.YES, "C2": D.NO}), export("b.json", {"C1": D.NO, "C2": D.NO})
            first, second, pairs = D.read_annotators([a, b], ["C1", "C2"])
            self.assertEqual([first.tolist(), second.tolist(), len(set(pairs))], [[True, False], [False, False], 1])
            c, d2 = export("e.json", {"C3": D.YES}), export("f.json", {"C3": D.YES})                    # a second pair on other comments
            self.assertEqual(len(set(D.read_annotators([a, b, c, d2], ["C1", "C2", "C3"])[2])), 2)
            for bad in ([a], [a, b, c], [a, export("c.json", {"C1": D.YES})], [a, export("d.json", {"C1": D.YES, "C2": "?"})]):
                with self.assertRaises(SystemExit):
                    D.read_annotators(bad, ["C1", "C2"])

    def test_annotators_from_sheets(self):
        import draw_train as D
        from openpyxl import Workbook
        with tempfile.TemporaryDirectory() as d:
            def book(name, tabs):
                w = Workbook()
                w.active.append(["Hướng dẫn"])
                for who, marks in tabs.items():
                    ws = w.create_sheet(who)
                    for row in [["Đã làm"], ["Mã câu", "Có khía cạnh?"], *marks.items()]:
                        ws.append(row)
                w.save(Path(d) / name)
                return Path(d) / name
            a = book("a.xlsx", {"Đức": {"C1": "Có", "C2": "Không"}})
            first, second, pairs = D.read_annotators([a, book("b.xlsx", {"Bích": {"C1": "Không", "C2": "Không"}})], ["C1", "C2"])
            self.assertEqual([pairs[0], first.tolist(), second.tolist()], [("Bích", "Đức"), [False, False], [True, False]])
            with self.assertRaises(SystemExit):
                D.read_annotators([a, book("c.xlsx", {"Bích": {"C1": "Có", "C2": None}})], ["C1", "C2"])

    def test_repeated_texts(self):
        import draw_train as D
        long = "Biển ở đây rất sạch, nước trong veo luôn!"
        texts = dict(C1=long, C2=long.replace(",", " ..."), C3="Đẹp quá", C4="Đẹp quá", C5="x" * 40, C6="y" * 40, C7="y" * 40)
        self.assertEqual(D.repeated(["C1", "C2", "C3", "C4", "C5"], texts, {"x" * 40}), {"C2", "C5"})
        self.assertEqual(D.repeated(["C7"], texts, set(), ["C6"]), {"C7"})


if __name__ == "__main__":
    unittest.main()
