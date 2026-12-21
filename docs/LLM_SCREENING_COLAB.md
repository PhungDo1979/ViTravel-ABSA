# ViTravel · Chạy sàng lọc LLM trên Google Colab

Dùng [notebook độc lập](../notebooks/ViTravel_LLM_Screening.ipynb) và [gói dữ liệu riêng](../clean/llm_screening/vitravel_input.json.gz). Notebook đã chứa mã cần thiết. Không cần clone repo, cấp API key hay đưa thư mục private lên Colab. Gói nén có chứa văn bản và nhãn tham chiếu pilot. Chỉ xử lý trên tài khoản, máy ảo và Drive được phép. Giữ quyền truy cập riêng, xóa hoặc làm mới các bản sao theo quy định của dự án.

## Chạy lần đầu

1. Mở [Google Colab](https://colab.research.google.com/), chọn **File → Upload notebook** và mở ViTravel_LLM_Screening.ipynb. Dùng phiên mới với **Runtime → Change runtime type → A100 GPU**.
2. Giữ **PILOT**, chọn **Runtime → Run all**. Cho phép kết nối Google Drive. Chọn tệp vitravel_input.json.gz khi hiện nút tải lên, không giải nén. Cũng có thể đặt sẵn tệp đúng tên trong MyDrive/ViTravel_Screening. Nếu không muốn lưu dữ liệu lên Drive, đặt USE_DRIVE=False trước khi chạy. Khi đó checkpoint chỉ tồn tại trong máy ảo.
3. Giữ **MODEL = AUTO**, **BATCH_SIZE = 0**. Ô 7 đọc VRAM còn trống và hiển thị cấu hình thực tế. [Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B) có [kho trọng số khoảng 65,5 GB](https://huggingface.co/Qwen/Qwen3-32B/tree/main). Nên có khoảng 70 GiB đĩa cục bộ trống khi tải lần đầu, kể cả khi dùng [NF4](https://huggingface.co/docs/transformers/main/quantization/bitsandbytes) vì trọng số được lượng tử hóa khi nạp. Nếu thiếu đĩa, chọn phiên mới hoặc 14B. Máy ảo xử lý văn bản tại Colab, không chuyển nội dung sang API chat.
4. **Đọc kết quả pilot**. Đối chiếu trước hết với 284 nhãn đa số, 105 có A, 179 không A, đã bỏ câu lỗi và 15 câu hòa. Ưu tiên recall từ 0,85, theo dõi riêng Cần Thơ. Đọc thêm precision, specificity và J. Mốc so sánh của dự án là J từ khóa 0,51. Dự đoán tất cả có A sẽ cho recall 1 nhưng J bằng 0. Nếu kết quả yếu hoặc nhiều câu có binary_mass thấp, kiểm tra pilot.zip trước khi dùng GPU cho toàn kho. Cảnh báo không chặn chế độ FULL.
5. Muốn quét toàn bộ thì đặt **MODE = "FULL"** ở ô cuối và chạy lại **chỉ ô cuối** nếu phiên còn sống. Nếu ngắt kết nối, mở lại cùng notebook, chọn FULL và Run all. Khi xong, full.zip được tải về trình duyệt và lưu cạnh checkpoint. Đặt bản tải về ở clean/llm_screening/full.zip để phân tích tiếp trong repo.

### Cấu hình AUTO và so sánh pilot

| VRAM trống khi nạp | Mô hình | Trọng số | Lô khởi đầu |
|---|---|---|---:|
| ≥74 GiB, GPU hỗ trợ BF16 | Qwen3-32B | BF16 | 16 |
| ≥30 GiB, chưa đủ điều kiện BF16 ở trên | Qwen3-32B | NF4 4-bit | 16 nếu ≥36 GiB, còn lại 8 |
| 19 đến dưới 30 GiB | Qwen3-14B | NF4 4-bit | 8 |
| Dưới 19 GiB, ví dụ T4 | Qwen3-8B | NF4 4-bit | 8 |

Đây là mức khởi đầu đề xuất. Khi hết bộ nhớ lúc suy luận, code chia đôi lô. Nếu hết bộ nhớ ngay khi nạp, dùng phiên trống hoặc chọn model nhỏ hơn. Đổi BATCH_SIZE về 4 hoặc 8 nếu cần. Dùng cùng model, trọng số và ngưỡng cho pilot và FULL.

Ô cuối tự tổng hợp pilot.zip hiện có trong runs với cùng gói đầu vào, prompt và ngưỡng. Xem comparison.csv cạnh ZIP, gồm recall, precision, J, recall Cần Thơ và sai số tuyệt đối trung bình số khía cạnh trên phần giao với KEY. Để thêm mốc 8B, chọn Qwen/Qwen3-8B ở ô 7 rồi chạy lại ô 7 và ô cuối với PILOT. Không tự tải model thứ hai. Nếu chuyển model để chạy FULL, chạy lại ô 7 trước. Kết quả 32B BF16 và 8B NF4 so sánh hai cấu hình triển khai, không cô lập tác động của số tham số.

### Chạy lại

- Kết quả nằm tại MyDrive/ViTravel_Screening/runs/<mã cấu hình>/. Mỗi lô lưu thành tệp riêng sau 64 câu pilot hoặc 256 câu train. Lô chưa ghi xong sẽ chạy lại. Notebook kiểm tra checksum và đủ ID trước khi dùng lại. Không chạy đồng thời hai phiên vào cùng thư mục.
- Mã cấu hình phụ thuộc đầu vào, model, revision, dtype, phiên bản thư viện, prompt, mã runtime lúc dựng notebook và ngưỡng. Đổi batch size không buộc tính lại. Đổi GPU dẫn đến đổi dtype hoặc phiên bản thư viện có thể tạo mã khác. Khi tự sửa mã suy luận hãy dựng lại notebook. Với snapshot mới, đổi tên hoặc di chuyển tệp đầu vào cũ trên Drive trước khi tải bản mới.
- Nếu môi trường đã nạp thư viện xung đột, khởi động lại phiên sau khi cài và chạy lại. Nếu trình duyệt chặn tải ZIP, lấy trực tiếp ở thư mục runs. Khi Drive có vấn đề, tránh chạy FULL trên máy ảo tạm nếu cần khôi phục sau khi ngắt.

## Dữ liệu và phạm vi đo

Snapshot S9. Từ 58.376 câu trong kiểm kê RC, loại thêm C069248 do trùng văn bản dài sau chuẩn hóa với tập đã khóa khi dò chéo điểm đến. **58.375 câu train, 161 video**. Hạ Long 9.800, Sa Pa 12.951, Đà Lạt 9.027, Nha Trang 8.081, Cần Thơ 13.657, Phú Quốc 4.859. Đã loại các video V1133 và V203, pilot, mẫu đo tỷ lệ cũ và các ID đánh giá khỏi danh sách train. 960 câu dành riêng cho hiệu chuẩn và kiểm tra bộ lọc được dự đoán để đối chiếu về sau, nhưng không tính vào 57.415 ứng viên khả dụng. Không cho người gán mù xem các dự đoán này.

Pilot riêng có thể cùng video với dev/test do pilot được rút trước khi chia video. Không dùng ID dev/test hay nhãn của dev/test để điều chỉnh. Chỉ văn bản bình luận và tiêu đề tối đa 180 ký tự cùng trích mô tả tối đa 220 ký tự đi vào mô hình, đã giảm thông tin liên hệ và URL. Không đưa ID, nhãn, cờ giữ riêng hay lý do chọn vào prompt. Không đảm bảo đã loại mọi yếu tố nhận dạng. Chỉ dùng bản gốc NFC được phép khi gán thật.

## Đọc kết quả

| Tệp | Cách sử dụng |
|---|---|
| run.json, prompt.txt | Cấu hình, phiên bản, số câu thực chạy và chỉ dẫn. |
| pilot.jsonl | Đối chiếu TP, FP, FN, TN qua comment_id và reference. |
| pilot_metrics.json | Chỉ số đa số, từng nơi, lưới ngưỡng, sai số đếm và hiện diện từng mã trên 145 câu giao với KEY. KEY và pilot chồng lấn. Lưới ngưỡng chỉ tính lại phát hiện có A. |
| train.jsonl | Một dòng trên mỗi ID, giữ cả dự đoán không có A. Chỉ ở full.zip. |
| summary.csv | Hai dòng mỗi nơi. all gồm cả mẫu kiểm tra, available loại 960 câu giữ riêng. |
| coverage.csv | 18 mã × 6 nơi. So available_comments với available_aspects. Xem videos, top_video_comments để phát hiện lệ thuộc một video. Các cột cực tính đếm A khả dụng. |

- p_has là softmax tương đối trên hai token 0 và 1, chưa hiệu chỉnh thành xác suất thực tế. binary_mass đo tổng xác suất hai token so với toàn từ vựng ở bước đầu. Điểm thấp ở cột này báo khả năng mô hình muốn trả lời ngoài khuôn. Không dùng điểm này để khẳng định đúng từng mã.
- has_aspect theo ngưỡng 0,5 mặc định. Sau khi chọn 1, bộ giải mã bắt buộc ít nhất một mã và cực tính. aspects giữ các cặp mã và cực tính, cho phép cùng mã ở nhiều đối tượng. categories và sentiments là các danh sách không lặp. travel_count loại VIDEO_QUALITY. has_implicit_aspect do mô hình dự đoán. has_dialect và dialect_candidates là **gợi ý từ điển** của repo, cần người xác nhận.
- truncated đánh dấu trường hợp cắt giữa bình luận quá dài. limit_reached đánh dấu câu còn muốn sinh tiếp sau 8 khía cạnh. Rà các ca này, bình luận bị lặp mã và các mẫu dự đoán âm trước khi quyết định crawl. Classifier có thể bỏ sót hàm ý hoặc tạo A thừa. Không dùng số dự đoán làm số GOLD. Chưa áp trần 150 câu/video hay rút 1.750 câu/điểm đến ở bước này.
- Nếu dùng pilot để chọn mô hình/ngưỡng, số đo trên pilot là nội bộ. Chỉ đối chiếu 580 câu FILTER sau khi người gán đã hoàn tất độc lập và cấu hình đã khóa. Giữ tách khỏi 120 IAA, 60 CALIBRATE và 200 DIAGNOSTIC.

## Tái tạo trên máy dự án

Đã tạo sẵn tệp cho lần chạy đầu. Để tái tạo cần snapshot đầy đủ, gồm clean/do_ty_le, clean/kiem_tra_rc, pilot/exports/KEY.json, meta và clean/comments_clean.jsonl. Khi cập nhật snapshot, kiểm tra lại split và các mẫu giữ riêng, sau đó chạy từ gốc repo.

```sh
python3 scripts/prepare_llm_screening.py
python3 scripts/build_screening_notebook.py
python3 scripts/test_llm_screening.py -v
```

Các kiểm thử ngoại tuyến dùng dự đoán giả lập để kiểm tra ID, thống kê, checkpoint và ZIP. Không đo chất lượng mô hình.
