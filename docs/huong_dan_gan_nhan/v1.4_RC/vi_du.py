"""Tình huống tự soạn. Chạy python3 vi_du.py ở thư mục này để kiểm tra hai bộ quy tắc."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copy
import subprocess
import importlib.util

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_absa as old

D, S, V = "DESTINATION", "SERVICE", "VIDEO"
P, N, U, Z = "positive", "negative", "undetermined", "neutral"


def make(text, ct, parts, title="", question=None):
    # parts chứa (A, mã, target, E, [(O, cực tính)]). Chỉ dùng cụm duy nhất trong ví dụ.
    aspects, ops, evs, links = [], {}, {}, []
    for i, (a, code, target, e, opinions) in enumerate(parts, 1):
        label = {s for _, s in opinions}
        sentiment = ("mixed" if len(label) > 1 else next(iter(label), Z))
        aid = "A" + str(i)
        aspects.append(dict(aspect_id=aid, aspect_text=a, aspect_category=code, target=target, sentiment=sentiment))
        assert a in e and text.count(e) == 1
        evs.setdefault(e, "E" + str(len(evs) + 1))
        for o, s in opinions:
            assert o in e and text.count(o) == 1
            ops.setdefault(o, "O" + str(len(ops) + 1))
            links.append(dict(aspect_id=aid, opinion_id=ops[o], evidence_id=evs[e], sentiment=s))

    def spans(values, key):
        return [{key: sid, "text": t, "start": text.index(t), "end": text.index(t) + len(t)} for t, sid in values.items()]

    r = dict(video_id="DEMO", video_title=title, video_description="", comment_id="DEMO",
             comment_text=text, aspect_sentiment=aspects, opinion_spans=spans(ops, "opinion_id"),
             evidence_spans=spans(evs, "evidence_id"), links=links)
    m = dict(comment_id="DEMO", video_id="DEMO", parent_comment_id="", language="vi", comment_type=ct,
             sarcasm="NO", dialect_markers="NONE", dialect_terms=[], question_aspects=question or [],
             context_used=["TITLE"] if title else [], transcript_segment_ids=[])
    return r, m


def errors(module, example):
    r, m = example
    report = module.Report()
    module.check_label_record(r, report)
    module.check_meta(m, report, {"DEMO"})
    module.check_consistency(r, m, report)
    return report.count("ERROR")


def main():
    mixed = "Phòng thoáng mát nhưng hơi nhỏ"
    good = [
        make("Biển đẹp nhưng vé đắt.", "OPINION", [
            ("Biển", "SCENERY", D, "Biển đẹp", [("đẹp", P)]),
            ("vé", "PRICE", D, "vé đắt", [("đắt", N)])], "Vé tham quan vịnh Hạ Long"),
        make(mixed, "OPINION", [("Phòng", "ACCOMMODATION", S, mixed, [("thoáng mát", P), ("hơi nhỏ", N)])]),
        make("Đẹp quá!", "OTHER", []),
        make("Vé đắt không?", "QUESTION", [], question=["PRICE"]),
        make("Ở đây đẹp quá!", "OPINION", [("", "SCENERY", D, "Ở đây đẹp quá", [("đẹp quá", P)])], "Vịnh Hạ Long"),
        make("Chợ đông.", "INFORMATION", [("Chợ", "CROWDING", D, "Chợ đông", [])]),
        make("Quán này cũng được.", "OPINION", [("Quán", "FOOD", S, "Quán này cũng được", [("cũng được", U)])]),
        make("Bãi biển và đồi cát đều đẹp", "OPINION", [
            (a, "SCENERY", D, "Bãi biển và đồi cát đều đẹp", [("đẹp", P)]) for a in ("Bãi biển", "đồi cát")]),
        make("Phòng sạch, có wifi.", "OPINION", [
            ("Phòng", "CLEANLINESS", S, "Phòng sạch", [("sạch", P)]),
            ("wifi", "FACILITIES", S, "có wifi", [])]),
        make("Clip hay, vé vào cổng 80k.", "VIDEO_OPINION", [
            ("Clip", "VIDEO_QUALITY", V, "Clip hay", [("hay", P)]),
            ("vé vào cổng", "PRICE", D, "vé vào cổng 80k", [])]),
        make("Video nói sai rồi, ở đây chưa từng có tuyết.", "VIDEO_OPINION", [
            ("Video", "VIDEO_QUALITY", V, "Video nói sai rồi", [("nói sai", N)]),
            ("tuyết", "WEATHER", D, "ở đây chưa từng có tuyết", [])])]
    bad = [
        make("Hay!", "VIDEO_OPINION", [("", "VIDEO_QUALITY", V, "Hay", [("Hay", P)])], "Hạ Long"),
        make("Cảm ơn", "INFORMATION", []),
        make("Biển đẹp", "VIDEO_OPINION", [("Biển", "SCENERY", D, "Biển đẹp", [("đẹp", P)])]),
        make("Phòng sạch", "QUESTION", [("Phòng", "CLEANLINESS", S, "Phòng sạch", [("sạch", P)])]),
        make("Clip hay, biển đẹp", "VIDEO_OPINION", [
            ("Clip", "VIDEO_QUALITY", V, "Clip hay", [("hay", P)]),
            ("biển", "SCENERY", D, "biển đẹp", [("đẹp", P)])])]
    with TemporaryDirectory() as temp:
        folder = Path(temp) / "scripts"
        folder.mkdir()
        for script in ("validate_absa.py", "absa_labelstudio.py"):
            copy(ROOT / "scripts" / script, folder)
        subprocess.run(["git", "apply", str(HERE/"tuong_thich.patch")], check=True, cwd=temp)
        spec = importlib.util.spec_from_file_location("candidate", folder/"validate_absa.py")
        rc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rc)
        for mod in [old, rc]:
            print(mod.__name__, "ca hợp lệ bị từ chối",
                  [i for i, x in enumerate(good, 1) if errors(mod, x)],
                  "ca sai lọt qua", [i for i, x in enumerate(bad, 1) if not errors(mod, x)])
        assert all(not errors(rc, x) for x in good) and all(errors(rc, x) for x in bad)


if __name__ == "__main__":
    main()
