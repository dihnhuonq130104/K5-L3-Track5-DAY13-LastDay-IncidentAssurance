# Data contract · Bảng dữ liệu chuyến đi (`chuyen_di`)

> Ví dụ hư cấu ở CaseCo. Hợp đồng giữa bên tạo dữ liệu và các bên dùng. Thay đổi hợp đồng là một quyết định: ghi vào `capstone/quyet-dinh/`.

**Bên tạo (owner):** Trưởng khối Vận hành
**Custodian:** Data Engineering
**Phiên bản:** 1.0
**Ngày hiệu lực:** 2026-12-02

## Schema và ý nghĩa

| Trường | Kiểu | Bắt buộc | Ý nghĩa |
| --- | --- | --- | --- |
| chuyen_id | văn bản | Có | Mã chuyến, duy nhất |
| hanh_khach_id | văn bản | Có | Mã hành khách |
| tai_xe_id | văn bản | | Mã tài xế; trống nếu hủy trước khi có tài xế nhận |
| kenh | văn bản | Có | ung_dung, doi_tac hoặc doanh_nghiep |
| doi_tac_id | văn bản | | Mã đối tác khi kenh là doi_tac |
| trang_thai | văn bản | Có | hoan_thanh hoặc huy |
| dat_luc | thời điểm | Có | Lúc khách đặt, giờ Việt Nam |
| ket_thuc_luc | thời điểm | | Lúc tài xế bấm kết thúc chuyến |
| gia_cuoc_vnd | số nguyên | | Giá cước của chuyến, đơn vị VND (đồng, không phải nghìn đồng); trống nếu chuyến hủy |

## Chất lượng

| Quy tắc | Ngưỡng | Đo bằng |
| --- | --- | --- |
| Đơn vị tiền của mọi thanh toán là VND | 100% | Truy vấn đếm mỗi ngày |
| gia_cuoc_vnd không âm | 100% | Truy vấn đếm mỗi ngày |

## Thay đổi

**Báo trước (ngày):** 14
**Báo qua:** Email tới người nhận thông báo của các bên dùng và kênh chat thay đổi dữ liệu của CaseCo
**Ai duyệt thay đổi:** Tổng giám đốc

## Bên dùng

| Bên dùng | Dùng vào việc gì | Người nhận thông báo |
| --- | --- | --- |
| Khối Tài chính | Đối soát doanh thu và lập báo cáo tài chính | Trưởng khối Tài chính |
| Khối Vận hành | Theo dõi số chuyến hoàn thành và chất lượng dịch vụ | Trưởng khối Vận hành |
| Marketing | Chia ngân sách theo doanh thu từng kênh | Trưởng Marketing |
| Nhóm Phân tích kinh doanh | Dựng dashboard doanh thu theo kênh | Trưởng nhóm Phân tích kinh doanh |
