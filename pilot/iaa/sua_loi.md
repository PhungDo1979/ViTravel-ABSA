# Pilot 300: lỗi schema, đã hết ERROR (19/12)

Nguồn: `pilot/iaa/issues.csv` (chạy lại `iaa.py` ngày 19/12). 168 ERROR (16/12) → 10 (sáng 18/12) → 1 (tối 18/12) → **0 ERROR**. WARN không bắt buộc sửa.

## Câu cuối cùng: B2, C008620 (sửa trực tiếp trong `pilot/exports/B2.json`, 19/12)

Lỗi [11.3]: khía cạnh "Đàn ông" (VIDEO_QUALITY, target VIDEO) có sentiment `negative` nhưng không nối tới OPINION nào.

Đã sửa (giữ nguyên nhận định của B2, chỉ bổ sung phần thiếu):
- Thêm OPINION "thoa son đỏ ché" (vị trí 14–29), link_sentiment `negative`.
- Thêm relation OPINION → ASPECT "Đàn ông" và OPINION → EVIDENCE (cả câu), theo đúng quy ước B2 dùng ở các câu khác.

**B2 cần làm lại đúng như trên trong dự án Pilot trên Label Studio rồi bấm Update.** Nếu không, lần export sau lỗi này sẽ quay lại.

Lưu ý khi phân xử: 5 người còn lại đều gán câu này là `OTHER`, không có khía cạnh nào (B1 có ghi chú hỏi nên gán OTHER hay VIDEO_QUALITY negative khi bình luận chê ngoại hình người trong video). Đây là bất đồng gán nhãn, để lúc phân xử quyết, không phải lỗi schema.
