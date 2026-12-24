# ViTravel-ABSA · Hướng dẫn cho AI

## Bắt đầu phiên

Đọc [MASTER_PLAN.md](MASTER_PLAN.md) trước. Đây là nguồn duy nhất để theo dõi quyết định, tiến độ và việc tiếp theo. Chỉ mở thêm tài liệu hoặc dữ liệu cần cho yêu cầu hiện tại. Trả lời ngắn gọn bằng tiếng Việt, trừ khi người dùng yêu cầu khác.

## Khi làm việc

- Nếu các nguồn khác nhau, dùng hướng dẫn đầy đủ đúng phiên bản của đợt gán cho quy tắc nhãn, đầu ra đã kiểm tra cho số liệu và [biên bản](meta/nghiem_thu.md) cho trạng thái nghiệm thu. Không suy ra việc đã hoàn tất chỉ vì đến hạn.
- Phân biệt kết quả đã đo, ước lượng và mục tiêu. Khi báo chỉ số, ghi rõ tập dữ liệu, số mẫu và nguồn kết quả.
- Giữ nguyên các tập đánh giá đã khóa. Không dùng test để chọn mô hình, prompt hay ngưỡng. Giữ nhãn kiểm tra bộ lọc tách khỏi quá trình chọn cấu hình.
- Giữ `.env`, `raw/`, `private/`, `clean/`, `tasks_*.json` và văn bản bình luận ngoài Git. Dùng ID và số liệu tổng hợp khi báo cáo.

## Kết thúc phiên

- Kiểm tra phần đã thay đổi và nêu rõ phần chưa xác minh.
- Khi có kết quả, quyết định hoặc tiến độ mới, cập nhật đúng mục trong `MASTER_PLAN.md` kèm ngày và liên kết bằng chứng. Tránh tạo thêm file kế hoạch, nhật ký phiên hoặc bản sao tài liệu.
- Nếu thay đổi ảnh hưởng đến lịch, đối chiếu với `../master-plan-vitravel/index.html` và báo rõ tình trạng đồng bộ.
