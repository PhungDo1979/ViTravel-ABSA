"""Build a private Stage 2 evaluation bundle from the existing two pilot runs."""
import csv
import gzip
import unicodedata
import json
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from absa_labelstudio import convert_task, pick_annotation
from llm_screening import read_bundle, json_bytes, digest
from prepare_llm_screening import safe

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "clean/llm_screening"


def blind_tasks(data):
    """Keep the NFC comment text for span offsets. Strip contact details in video metadata."""
    expected = {r["id"]: r["video"] for r in data["train"] if r["reserved"] == "FILTER"}
    with (ROOT / "clean/kiem_tra_rc/mu.csv").open(encoding="utf-8-sig") as f:
        order = [r["comment_id"] for r in csv.DictReader(f) if r["comment_id"] in expected]
    tasks = {}
    with (ROOT / "clean/comments_clean.jsonl").open(encoding="utf-8") as f:
        for row in map(json.loads, f):
            cid = row["comment_id"]
            if cid not in expected:
                continue
            assert cid not in tasks and row["video_id"] == expected[cid]
            entry = {k: row[k] for k in ("comment_id", "video_id", "language", "parent_comment_id")}
            entry["comment_text"] = unicodedata.normalize("NFC", row["comment_text"])
            for name in ("video_title", "video_description"):
                entry[name] = unicodedata.normalize("NFC", safe(row.get(name, "")))
            entry.update(annotation_round=0, selection_strategy="RANDOM")
            tasks[cid] = {"data": entry}
    assert len(set(order)) == len(order) == len(tasks) == 580
    assert not set(tasks).intersection(data["labels"])
    (BASE / "tasks_filter_580.json").write_bytes(json_bytes([tasks[i] for i in order]))


def main():
    data, sha = read_bundle(BASE / "vitravel_input.json.gz")
    with ZipFile(ROOT / "pilot.zip") as v1, ZipFile(ROOT / "pilot_v2.zip") as v2:
        cfg = json.loads(v2.read("run.json"))
        assert sha == json.loads(v1.read("run.json"))["config"]["input_sha256"] == cfg["input_sha256"]
        old = {r["comment_id"]: r for r in map(json.loads, v1.read("pilot.jsonl").splitlines())}
        new = {r["comment_id"]: r for r in map(json.loads, v2.read("predictions.jsonl").splitlines())}
    assert set(old) == set(new) == set(data["labels"])
    refs = {}
    for task in json.loads((ROOT / "pilot/exports/KEY.json").read_text(encoding="utf-8")):
        record, _, _ = convert_task(task, pick_annotation(task))
        cid = record["comment_id"]
        if cid not in data["key"]:
            continue
        aspects = record["aspect_sentiment"]
        assert [a["aspect_category"] for a in aspects] == data["key"][cid]
        pred = new[cid]["scores"]
        refs[cid] = dict(
            gold=[[a["aspect_category"], a["sentiment"]] for a in aspects],
            v1=[[a["category"], a["sentiment"]] for a in old[cid]["aspects"]],
            text=pred["binary_text"]["p_has"], context=pred["binary_context"]["p_has"])
    rows = [dict(id=x["id"], destination=x["destination"], video=x["video"], text=x["text"],
                 **data["videos"][x["video"]]) for x in data["pilot"] if x["id"] in refs]
    assert len(refs) == len(rows) == len(data["key"]) == 145
    print("Số A mỗi câu", Counter(len(x["gold"]) for x in refs.values()))
    raw = json_bytes(dict(schema="stage2-1", rows=rows, refs=refs, input_sha256=sha,
                          model=cfg["model"], revision=cfg["revision"]))
    path = BASE / "stage2_pilot.json.gz"
    path.write_bytes(gzip.compress(raw, mtime=0))
    print(path, path.stat().st_size, "bytes", digest(raw))
    blind_tasks(data)


if __name__ == "__main__":
    main()
