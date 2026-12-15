# Golden record · Tài xế

> Ví dụ hư cấu ở CaseCo. Ba hệ thống cùng giữ thông tin tài xế: `tai_xe_ung_dung`, `tai_xe_ho_so`, `tai_xe_thanh_toan`. File này ghi quy tắc chọn nguồn (survivorship) cho từng trường.

**Owner của dữ liệu tài xế:** Trưởng nhóm Quản lý tài xế
**Steward:** Steward dữ liệu tài xế

| Trường | Nguồn ưu tiên 1 | Nguồn ưu tiên 2 | Khi hai nguồn mâu thuẫn |
| --- | --- | --- | --- |
| Họ tên | `tai_xe_ho_so` (đã đối chiếu giấy tờ tùy thân) | `tai_xe_ung_dung` (tài xế tự khai) | So sau khi bỏ dấu và chữ hoa: nếu giống nhau thì lấy bản của `tai_xe_ho_so`; nếu khác thật thì giữ bản hồ sơ và steward kiểm lại giấy tờ trong 3 ngày làm việc |
| Số điện thoại liên lạc | `tai_xe_ung_dung` (nơi tài xế tự cập nhật số đang dùng) | `tai_xe_ho_so` | Lấy bản có `cap_nhat` mới hơn giữa hai nguồn; nếu `tai_xe_thanh_toan` có số khác và mới hơn cả hai, steward gọi xác nhận trước khi đổi, không tự gộp |
| Biển số xe | `tai_xe_ho_so` (đã kiểm giấy đăng ký xe) | `tai_xe_ung_dung` | Luôn lấy bản hồ sơ; nếu ứng dụng có biển số khác và mới hơn, yêu cầu tài xế nộp giấy đăng ký xe trong 7 ngày rồi mới cập nhật hồ sơ |
| Tài khoản nhận tiền | `tai_xe_thanh_toan` (nơi trường này sinh ra) | Không lấy từ nguồn khác | Không gộp tự động vì sai là tiền đi nhầm người: mọi thay đổi phải có tên chủ tài khoản khớp họ tên trong `tai_xe_ho_so` (sau khi bỏ dấu) và steward gọi lại số điện thoại đã xác minh; giữ tài khoản cũ đến khi xác nhận xong |

Áp vào TX0023: họ tên **Hoàng Thị An** (hồ sơ, 6/2025), số điện thoại **09xx xxx 521** (ứng dụng và hồ sơ trùng nhau; số 802 của thanh toán, 11/2026, chờ steward gọi xác nhận), biển số **51A-xxx.12** (hồ sơ 6/2025, mới hơn bản .63 của ứng dụng 12/2024), tài khoản nhận tiền **Ngân hàng C · xxxx4448** (thanh toán).

## Bản ghi trùng

Ứng dụng tài xế có các mã kết thúc bằng `-B`: cùng một người đăng ký hai lần. Quy tắc gộp của nhóm:

- Nhận ra là một người khi mã `-B` và mã gốc (bỏ đuôi `-B`) có cùng số điện thoại, và họ tên giống nhau sau khi bỏ dấu và chữ hoa.
- Giữ mã gốc (không có `-B`), vì mã gốc là mã có trong `tai_xe_ho_so` và `tai_xe_thanh_toan`.
- Các chuyến cũ của mã `-B` được gán lại sang mã gốc; mã `-B` đánh dấu "đã gộp" và giữ lại để tra cứu, không xóa.
- Steward dữ liệu tài xế đề xuất danh sách gộp, Trưởng nhóm Quản lý tài xế duyệt; xử lý xong trong 5 ngày làm việc kể từ khi phát hiện.
