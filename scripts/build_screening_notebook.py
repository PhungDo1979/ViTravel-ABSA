"""Regenerate notebooks/ViTravel_LLM_Screening.ipynb from the offline-tested module."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "scripts/llm_screening.py").read_text(encoding="utf-8")
OUT = ROOT / "notebooks/ViTravel_LLM_Screening.ipynb"
cells = []


def add(text, markdown=False):
    cell = dict(cell_type="markdown" if markdown else "code", metadata={},
                id=f"vit-{len(cells):02}", source=(text.strip() + "\n").splitlines(keepends=True))
    if not markdown:
        cell.update(outputs=[], execution_count=None)
    cells.append(cell)


add("""# ViTravel-ABSA · Sàng lọc bình luận trên GPU

**1.** Chọn **Runtime → Change runtime type → A100 GPU**. Dùng phiên mới.
**2.** Chạy **Run all**, cấp quyền Drive riêng và chọn `vitravel_input.json.gz` nếu chưa có trong MyDrive/ViTravel_Screening. Notebook lưu một bản vào thư mục đó để chạy tiếp. Chỉ dùng không gian được phép xử lý dữ liệu nghiên cứu.
**3.** Lần đầu chạy **PILOT**. Xem recall, precision và J ở cuối. Khi muốn quét toàn kho, đổi **MODE** ở ô cuối sang **FULL** và chạy lại riêng ô đó. Khi Colab ngắt, kết nối lại rồi Run all với cùng cấu hình.

**AUTO** chọn [Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B) trên A100 còn ít nhất 30 GiB trống. Từ 74 GiB trống dùng BF16, dưới mức này dùng NF4. Chừa khoảng 70 GiB đĩa cục bộ cho lần tải đầu. Mô hình chạy ngay trong máy ảo Colab. Không gọi dịch vụ suy luận bên ngoài. `PILOT` và `FULL` đều dùng chung checkpoint. Kết quả là dự đoán phục vụ lấy mẫu, chưa qua phân xử.""", True)
add('''#@title 1 · Cài thư viện trong phiên Colab GPU
import torch
if not torch.cuda.is_available():
    raise RuntimeError("Chọn Runtime → Change runtime type → GPU, sau đó chạy lại.")
print(torch.cuda.get_device_name(), round(torch.cuda.get_device_properties(0).total_memory/2**30,1), "GiB")
%pip -q install "transformers==4.57.3" "accelerate==1.12.0" "bitsandbytes==0.49.2" "tqdm>=4.66"
''')
add('''#@title 2 · Đọc gói dữ liệu riêng và đặt nơi lưu checkpoint
from pathlib import Path
from google.colab import drive, files
USE_DRIVE = True #@param {type:"boolean"}
if USE_DRIVE:
    drive.mount("/content/drive")
    ROOT = Path("/content/drive/MyDrive/ViTravel_Screening")
else:
    ROOT = Path("/content/ViTravel_Screening")
    print("Chỉ lưu tạm. Khi máy ảo bị xóa sẽ mất checkpoint.")
ROOT.mkdir(parents=True, exist_ok=True)
INPUT = ROOT / "vitravel_input.json.gz"
if not INPUT.is_file():
    print("Chọn đúng một tệp vitravel_input.json.gz")
    uploaded = files.upload()
    if len(uploaded) != 1:
        raise ValueError("Thiếu gói dữ liệu hoặc chọn nhiều tệp.")
    blob = next(iter(uploaded.values()))
    import gzip, json
    if json.loads(gzip.decompress(blob))["meta"]["schema"] != 1:
        raise ValueError("Sai định dạng gói")
    INPUT.write_bytes(blob)
    del uploaded, blob
print(INPUT, INPUT.stat().st_size, "bytes")
''')
for title, code in zip(["3 · Quy tắc sàng lọc theo sổ tay RC", "4 · Xử lý từng lô", "5 · Lưu tiến độ và tính chỉ số", "6 · Thống kê và xuất ZIP"],
                       SOURCE.split("# %% ")):
    if cells[-1]["id"] != "vit-02":
        code = code.split("\n", 1)[1]
    add("#@title " + title + "\n" + code)
add('''#@title 7 · Tự chọn mô hình theo VRAM trống và kiểm tra dữ liệu
import importlib.metadata as metadata
import shutil
MODEL = "AUTO" #@param ["AUTO", "Qwen/Qwen3-32B", "Qwen/Qwen3-14B", "Qwen/Qwen3-8B", "Qwen/Qwen3-4B"]
BATCH_SIZE = 0 #@param {type:"integer"}
DATA, INPUT_HASH = read_bundle(INPUT)
print(DATA["meta"])
print("Train", len(DATA["train"]), "Pilot", len(DATA["pilot"]), "KEY giao pilot", len(DATA["key"]))
if "ENGINE" in globals():
    del ENGINE
gc.collect()
torch.cuda.empty_cache()
free_gib = torch.cuda.mem_get_info()[0] / 2**30
chosen, precision, batch = gpu_plan(free_gib, torch.cuda.is_bf16_supported(), MODEL, BATCH_SIZE)
disk_gib = shutil.disk_usage("/content").free / 2**30
print(f"{chosen} · {precision} · {batch} câu/lô · trống {free_gib:.1f} GiB VRAM và {disk_gib:.1f} GiB đĩa", flush=True)
if chosen == "Qwen/Qwen3-32B" and disk_gib < 70:
    print("Nếu chưa cache 32B và thiếu đĩa, chọn phiên mới hoặc Qwen/Qwen3-14B.")
ENGINE, REVISION, DTYPE = load_qwen(DATA["videos"], chosen, precision)
CONFIG = dict(input_sha256=INPUT_HASH, model=chosen, revision=REVISION, dtype=DTYPE,
              quantization=precision, prompt_sha256=digest(PROMPT.encode()),
              runtime_sha256="RUNTIME_HASH",
              versions={p: metadata.version(p) for p in ["torch", "transformers", "accelerate", "bitsandbytes"]})
print(chosen, REVISION, DTYPE, "· Đã nạp mô hình")
'''.replace("RUNTIME_HASH", hashlib.sha256(SOURCE.encode()).hexdigest()))
add("""## 8 · Chạy và kiểm tra kết quả

- **PILOT** đối chiếu nhãn có/không khía cạnh trên 284 câu đa số. Mục tiêu recall ≥ 0,85. Mốc J từ khóa cũ là 0,51, J = recall + specificity − 1. Đọc cả precision và số TP, FP, FN, TN. Pilot nhỏ và đã được dùng khi thiết kế hướng dẫn.
- **So sánh tùy chọn**. Nếu đã có pilot 8B cùng gói, prompt và ngưỡng trong Drive, bảng dưới tự ghép kết quả. Để đo thêm, chọn Qwen/Qwen3-8B tại ô 7, chạy lại ô 7 và ô cuối ở PILOT. Đặt lại AUTO và chạy ô 7 nếu muốn dùng 32B cho FULL.
- **FULL** chạy tiếp trên toàn bộ kho train hợp lệ. Không bỏ câu điểm thấp. Tốc độ và thời gian còn lại hiển thị trên thanh tiến độ. Không chạy hai phiên ghi cùng một thư mục.
- `THRESHOLD` là ngưỡng của điểm tương đối giữa 1 và 0. Thay đổi sẽ tạo thư mục checkpoint mới, vì mã chi tiết chỉ được giải mã khi vượt ngưỡng. Không có bước tự động thay đổi ngưỡng theo nhãn.
- Tải ZIP ở cuối ô. `full.zip` đã bao gồm kết quả pilot, dự đoán từng câu, `summary.csv` và ma trận `coverage.csv`. Không gửi bản chứa văn bản lên kho công khai.""", True)
add('''#@title Chọn chế độ rồi chạy ô này
MODE = "PILOT" #@param ["PILOT", "FULL"]
THRESHOLD = 0.5 #@param {type:"number"}
DOWNLOAD = True #@param {type:"boolean"}
result = screen(DATA, ENGINE, dict(CONFIG, threshold=THRESHOLD), ROOT / "runs", batch, MODE)
import pandas as pd
metrics = json.loads((result.parent / "report/pilot_metrics.json").read_text())
comparison = pd.DataFrame(compare_pilots(ROOT / "runs", dict(CONFIG, threshold=THRESHOLD)))
if not comparison.empty:
    print("Pilot cùng đầu vào, prompt và ngưỡng")
    display(comparison.round(3))
    comparison.to_csv(result.parent / "comparison.csv", index=False)
print("Lưới ngưỡng của mô hình đang chạy")
display(pd.DataFrame(metrics["threshold_grid"]).T.round(3))
if MODE == "FULL":
    display(pd.read_csv(result.parent / "report/summary.csv"))
    matrix = pd.read_csv(result.parent / "report/coverage.csv")
    display(matrix.pivot(index="category", columns="destination", values="available_comments"))
if DOWNLOAD:
    files.download(str(result))
''')
if __name__ == "__main__":
    notebook = dict(cells=cells, nbformat=4, nbformat_minor=5,
                    metadata=dict(accelerator="GPU", colab=dict(name=OUT.name),
                                  kernelspec=dict(name="python3", display_name="Python 3", language="python")))
    OUT.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
