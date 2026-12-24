"""Generate notebooks/ViTravel_Train_Filter.ipynb from scripts/llm_screening.py. Edit the code there, never in the notebook."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts/llm_screening.py"
OUT = ROOT / "notebooks/ViTravel_Train_Filter.ipynb"

INTRO = """# ViTravel-ABSA · Lọc câu train trên Colab L4

Đây là notebook duy nhất của bộ lọc train. Quy trình và lý do nằm ở `docs/BO_LOC_TRAIN.md`.

**Chuẩn bị.** Chọn **Runtime → Change runtime type → L4 GPU**. Trong `MyDrive/ViTravel_Screening` cần có hai tệp, đều là dữ liệu riêng.
- `vitravel_input.json.gz`, gói đã dùng cho các lần pilot trước.
- `Doc_lai_pilot_v1.4.xlsx`, phiếu 284 câu mà CN đã điền đủ cột `label`.

**Chạy.** Bấm **Run all**. Phần A chấm pilot bằng ba mô hình, phần B chọn và khóa cấu hình theo quy tắc đã chốt, phần C quét kho.

**Nếu phần B báo ô `label` trống.** Điền cột F trong trang `Đọc lại` theo mục 5.4 của v1.4, nhập `1` nếu có ít nhất một khía cạnh và `0` nếu không. Lưu phiếu vào đúng đường dẫn trên Drive. Tính lại `MIN_AUC` theo mục 6 của `docs/BO_LOC_TRAIN.md`, rồi chạy lại ô B và C trong cùng phiên. Nếu đã ngắt phiên, bấm **Run all** để dùng lại các gói pilot đã lưu.

**Khi bị ngắt.** Kết nối lại rồi Run all. Mọi kết quả nằm trong `MyDrive/ViTravel_Screening/train_filter` nên máy chạy tiếp từ khối đang dở. Không mở hai phiên cùng lúc."""

SETUP = '''#@title 1 · Check the GPU and install packages
import os
os.environ["PYTORCH_ALLOC_CONF"] = os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
import torch
if not torch.cuda.is_available():
    raise RuntimeError("Select Runtime > Change runtime type > L4 GPU, then run again.")
vram = torch.cuda.get_device_properties(0).total_memory / 2**30
print(torch.cuda.get_device_name(), f"{vram:.1f} GiB")
if vram < 21 or not torch.cuda.is_bf16_supported():
    raise RuntimeError("A GPU with at least 22 GB and BF16 support is required, such as L4. T4 is not enough.")
%pip -q install "transformers==5.27.1" "accelerate==1.12.0" "bitsandbytes==0.49.2" "tqdm>=4.66"'''

DRIVE = '''#@title 2 · Mount Drive
from pathlib import Path
from google.colab import drive, files
drive.mount("/content/drive")
ROOT = Path("/content/drive/MyDrive/ViTravel_Screening")
if not (ROOT / "vitravel_input.json.gz").is_file():
    raise FileNotFoundError(f"Upload vitravel_input.json.gz to {ROOT}, then run again.")
OUT_DIR = ROOT / "train_filter"'''

PILOT = '''#@title A · Compare the models on the 284 pilot comments
QWEN3_32B = True #@param {type:"boolean"}
GEMMA_4_31B = True #@param {type:"boolean"}
SEA_LION_V5_27B = True #@param {type:"boolean"}
DATA, BUNDLE_SHA = read_bundle(ROOT / "vitravel_input.json.gz")
if "SCORER" in globals():
    del SCORER
for name, enabled in zip(MODELS, (QWEN3_32B, GEMMA_4_31B, SEA_LION_V5_27B)):
    if not enabled or (OUT_DIR / "lock.json").exists():
        continue
    gc.collect()
    torch.cuda.empty_cache()
    free_disk()
    try:
        run_pilot(name, DATA, BUNDLE_SHA, OUT_DIR)
    except Exception as error:               # one failing model must not block the others
        print(f"SKIPPED {name}: {type(error).__name__}: {str(error)[:300]}")
print("Finished:", [p.stem for p in sorted((OUT_DIR / "pilot").glob("*.zip"))])'''

LOCK = '''#@title B · Select and lock the configuration
LABELS = "v1.4" #@param ["v1.4", "v1.3"]
#@markdown v1.4 cần đủ 284 nhãn trong cột F (`label`) của phiếu trên Drive. Chỉ chọn v1.3 khi dùng phương án dự phòng đã chốt và ghi rõ trong nhật ký QC.
MIN_AUC = 0.817 #@param {type:"number"}
sheet = ROOT / "Doc_lai_pilot_v1.4.xlsx"
if LABELS == "v1.4" and not sheet.is_file():
    raise FileNotFoundError(f"Chưa tìm thấy {sheet}. Tải phiếu đã điền vào đường dẫn này rồi chạy lại ô B.")
CONFIG = lock_config(OUT_DIR, sheet if LABELS == "v1.4" else None, MIN_AUC)
print("\\nCopy this block into meta/qc_log.md:\\n")
print(f"### Train filter lock, {CONFIG['date']}\\n```json\\n{json.dumps(CONFIG, ensure_ascii=False, indent=1)}\\n```")'''

SCAN = '''#@title C · Scan the train pool
FULL_SCAN = True #@param {type:"boolean"}
#@markdown Bỏ chọn nếu chỉ muốn phần 1, tối đa 400 câu mỗi video. Phần 1 luôn chạy trước và dùng được ngay khi xong.
if CONFIG["bundle_sha256"] != BUNDLE_SHA or CONFIG["prompt_sha256"] != digest(PROMPTS[CONFIG["prompt"]].encode()):
    raise ValueError("The input bundle or prompt differs from the locked configuration.")
if "SCORER" not in globals():
    gc.collect()
    torch.cuda.empty_cache()
    free_disk()
    SCORER = load_scorer(CONFIG["model"], DATA["videos"])
verify_pilot(SCORER, DATA, CONFIG, OUT_DIR)
files.download(str(scan_train(SCORER, DATA, CONFIG, OUT_DIR, FULL_SCAN)))'''


def build_notebook():
    cells = []

    def add(text, kind="code"):
        cell = dict(cell_type=kind, metadata={}, id=f"filter-{len(cells):02}", source=(text.strip() + "\n").splitlines(keepends=True))
        if kind == "code":
            cell.update(outputs=[], execution_count=None)
        cells.append(cell)
    add(INTRO, "markdown")
    add(SETUP)
    add(DRIVE)
    for i, section in enumerate(SOURCE.read_text(encoding="utf-8").split("\n# %% ")):
        title, code = ("Models, prompts and parameters", section) if i == 0 else section.split("\n", 1)
        add(f"#@title {i + 3} · {title}\n{code}")
    for text in (PILOT, LOCK, SCAN):
        add(text)
    return json.dumps(dict(cells=cells, nbformat=4, nbformat_minor=5,
                           metadata=dict(accelerator="GPU", colab=dict(name=OUT.name, gpuType="L4"),
                                         kernelspec=dict(name="python3", display_name="Python 3"), language_info=dict(name="python"))),
                      ensure_ascii=False, indent=1) + "\n"


if __name__ == "__main__":
    OUT.write_text(build_notebook(), encoding="utf-8")
    print(OUT)
