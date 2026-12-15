# Tiêu chuẩn · Số điện thoại hành khách

> CaseCo là công ty giả lập.

- **Tầng quy tắc:** tiêu chuẩn (cụ thể, đo được).
- **Người duyệt:** hội đồng dữ liệu (chủ tịch ký).
- **Người thi hành:** Trưởng Data Engineering (custodian) thực hiện; Steward dữ liệu chuyến đi giữ quy tắc và kiểm.
- **Ngày xem lại:** 15/3/2027.

## Nội dung

1. Mọi số điện thoại lưu theo định dạng E.164 (ví dụ `+84901234567`).
2. Số không chuẩn hoá được về E.164 thì gắn nhãn sai định dạng và loại khỏi mọi danh sách gửi tin.
3. Steward viết quy tắc chuyển đổi chi tiết; việc ban hành quy tắc đó nằm ở tầng steward, trong khuôn khổ tiêu chuẩn này.

## Đo tuân thủ

| Chỉ số | Ngưỡng | Người đọc | Tần suất | Người hành động khi vượt ngưỡng |
|---|---|---|---|---|
| Tỷ lệ số sai định dạng trong bảng hành khách (hiện 7%) | Dưới 1% | Steward | Hằng tuần; báo con số tại phiên hội đồng | Steward yêu cầu Data Engineering chuẩn hoá lại và báo chủ tịch hội đồng nếu hai tuần liền vượt |
| Số sai định dạng trong danh sách gửi tin | 0% | Steward | Trước mỗi đợt gửi | Steward chặn đợt gửi cho tới khi lọc xong |
