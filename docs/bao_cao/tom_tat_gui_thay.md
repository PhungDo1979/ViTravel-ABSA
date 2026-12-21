# ViTravel-ABSA: tóm tắt thiết kế xin thầy góp ý (trước cổng 24/12/2026)

Paper 1 (bộ dữ liệu và benchmark) dự kiến nộp *Language Resources and Evaluation* ngày 25/03/2027. Những điểm dưới đây khó sửa sau khi bắt đầu gán tập test (25/12), nên nhóm xin ý kiến thầy trước.

## Hiện trạng

- Dữ liệu khóa 09/12: 202.556 bình luận thô, 197.531 giữ lại, 6 điểm đến, 196 video GOLD và 1.299 video POOL.
- Pilot 300 câu, 6 người gán độc lập, đo lại 18/12 sau khi sửa lỗi schema: κ target, category, sentiment lần lượt 0,772, 0,778, 0,842. Cả ba vượt mức tối thiểu 0,60; sentiment đạt mục tiêu 0,80 của hướng dẫn, target và category chưa (mục 14.4). F1 span khía cạnh là 0,47 nếu tính khớp chính xác và 0,63 nếu tính chồng lấn; phần lớn lệch do một người khoanh span rộng hơn người kia. Dự thảo hướng dẫn v1.4 thêm quy tắc ranh giới span (`docs/huong_dan_gan_nhan/ABSA_Du_Lich_Annotation_Guidelines_version1.4_DoThiMinhPhung.docx`).
- Tỷ lệ câu có khía cạnh r = 39%, trung bình m = 1,34 khía cạnh mỗi câu có khía cạnh.

## Năm điểm xin thầy cho ý kiến

1. **Quy mô và cách lấy train.** Mỗi điểm đến có 1.750 câu train, 250 dev, 500 test, như hướng dẫn. Nếu lấy mẫu tự nhiên, 2.500 câu chỉ cho khoảng 1.100–1.550 khía cạnh, không đạt mức 2.000. Vì vậy test và dev giữ phân bố tự nhiên, còn train lọc bớt câu ít thông tin (mục 2.4.1) và ghi `selection_strategy`. Đến tuần 6, nếu một điểm đến vẫn thiếu khía cạnh, nhóm tăng số câu train của điểm đến đó (mục 2.4.2). VIDEO_QUALITY được tính vào mốc 2.000 khía cạnh; §5 báo thêm số khía cạnh không tính VIDEO_QUALITY.
2. **Đáp án và phân xử khi không có người phân xử riêng.** Đáp án 150 câu (100 câu sát hạch, 50 câu đào tạo) lấy từ nhãn trung tâm của 6 người. Câu tranh chấp do CN quyết. Khi gán test, mỗi câu do một cặp người thuộc hai miền khác nhau gán, cặp xoay vòng qua 3 tuần. Câu nào cặp không thống nhất thì một người ở miền thứ ba làm người thứ ba (mục 13.2). Hạn chế sẽ ghi trong bài: người được sát hạch cũng góp phiếu vào đáp án.
3. **Ngưỡng F1 span khi sát hạch (mục 13.5).** Hướng dẫn chưa nói rõ tính theo khớp chính xác hay chồng lấn. Chạy thử với đáp án nháp: theo chồng lấn 5/6 người đạt, theo chính xác 2/6 người đạt. Nhóm chọn chồng lấn cho sát hạch, còn bài báo báo cáo cả hai. Xin thầy cho ý kiến nếu thấy nên chặt hơn.
4. **Chia tập.** Chia theo video, phân tầng theo điểm đến × loại video. Mỗi video đóng góp tối đa 150 câu. Ngoài test còn có tập chẩn đoán ngữ cảnh (103–150 câu mỗi điểm đến) và tập chẩn đoán phương ngữ, đều lấy từ video test. Phương ngữ chỉ có 36 câu miền Bắc, 38 câu miền Trung, 45 câu miền Nam, thấp hơn mức 150–200 của hướng dẫn. Bài báo sẽ ghi số thật thay vì nới tiêu chí (mục 2.4.5). Kết quả: `meta/split/README.md`.
5. **Benchmark.** Mọi thiết lập chạy 5 seed, dùng bootstrap và paired bootstrap có hiệu chỉnh Holm. LLM gồm ít nhất 1 mô hình đóng và 2 mô hình mở, có kiểm tra nhiễm dữ liệu.

## Xin thầy xác nhận lịch

- Thầy có đọc được bản thảo v1.0 trong khoảng **05–18/03/2027** không?
- Lần góp ý chính tập trung vào: đóng góp của bài so với các bộ ABSA tiếng Việt đã có; phương pháp gán nhãn và hạn chế; thiết kế benchmark; mục đạo đức và Data availability (Zenodo hạn chế truy cập trước khi nộp, công khai sau khi bài được nhận); chọn tạp chí.
