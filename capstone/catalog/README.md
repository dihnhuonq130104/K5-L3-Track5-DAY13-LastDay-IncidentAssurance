# Catalog dữ liệu CaseCo

> Ví dụ hư cấu ở CaseCo. Owner của file này: steward dữ liệu. Bắt đầu ở Lab 3 (Ngày 3), cập nhật suốt khóa.

Catalog trả lời: có dữ liệu gì, ở đâu, của ai, nghĩa là gì. Lineage nằm ở các file `lineage-*.md` cùng thư mục.

Quy tắc, kiểm tra tự động sẽ báo lỗi nếu sai:

- Owner là **một chức danh**, không phải một đơn vị. IT và Data Engineering là custodian, không làm owner.
- Cột “Dữ liệu cá nhân” ghi **Có** hoặc **Không**.
- Mỗi bộ dữ liệu xuất hiện trong một sơ đồ lineage phải có một dòng ở đây.
- Mô tả do AI viết mà chưa ai duyệt: mở đầu bằng `[AI, chưa duyệt]`. Dòng đó chưa được tính là đã có mô tả.

| Bộ dữ liệu | Mô tả | Owner | Steward | Custodian | Dữ liệu cá nhân | CDE | Nguồn tạo ra |
| --- | --- | --- | --- | --- | --- | --- | --- |
| su_kien_ung_dung | Nhật ký sự kiện đặt, nhận, kết thúc chuyến từ ứng dụng; nguồn của định nghĩa C | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng đội ứng dụng đặt xe | Có | chuyen_id, loai, luc | Ứng dụng đặt xe |
| chuyen_di | Một dòng mỗi chuyến: kênh, trạng thái, thời điểm đặt và kết thúc, giá cước | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng Data Engineering | Có | trang_thai, ket_thuc_luc, kenh, gia_cuoc_vnd | Ứng dụng đặt xe |
| thanh_toan | Một dòng mỗi lần thanh toán: số tiền, đơn vị, trạng thái, thời điểm hoàn tiền | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | so_tien, don_vi, trang_thai | Hệ thống thanh toán |
| stg_chuyen_di | Chuyến đã hoàn thành, lọc từ chuyen_di | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Trưởng Data Engineering | Có | kenh, ket_thuc_luc | du-lieu/sql/01_stg_chuyen_di.sql |
| stg_thanh_toan | Thanh toán thành công, lọc từ thanh_toan; chưa quy đổi đơn vị tiền | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | so_tien, don_vi | du-lieu/sql/02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh | Số chuyến và doanh thu theo ngày, theo kênh | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | doanh_thu_vnd, so_chuyen | du-lieu/sql/03_doanh_thu_theo_kenh.sql |
| dashboard_doanh_thu | Doanh thu theo tuần, theo kênh, kèm % so tuần trước; Ban điều hành và Marketing đọc | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | doanh_thu_vnd, thay_doi_pct | du-lieu/sql/04_dashboard_doanh_thu.sql |
| phan_bo_ngan_sach | Tỷ lệ ngân sách Marketing tuần tới theo doanh thu tuần mới nhất của từng kênh | Trưởng Marketing | Steward dữ liệu doanh thu | Trưởng Data Engineering | Không | ty_le_ngan_sach | du-lieu/sql/05_phan_bo_ngan_sach.sql |
| tai_xe_ung_dung | Hồ sơ tài xế do tài xế tự khai trên ứng dụng; có bản ghi trùng mã `-B` | Trưởng nhóm Quản lý tài xế | Steward dữ liệu tài xế | Trưởng Data Engineering | Có | tai_xe_id, sdt | Ứng dụng tài xế |
| tai_xe_ho_so | Hồ sơ tài xế đã đối chiếu giấy tờ | Trưởng nhóm Quản lý tài xế | Steward dữ liệu tài xế | Trưởng Data Engineering | Có | ho_ten, bien_so | Nhóm Quản lý tài xế |
| tai_xe_thanh_toan | Thông tin nhận tiền của tài xế trong hệ thống thanh toán | Trưởng nhóm Quản lý tài xế | Steward dữ liệu tài xế | Trưởng Data Engineering | Có | tai_khoan_nhan_tien | Hệ thống thanh toán |

Cột CDE: ghi tên các cột là phần tử dữ liệu trọng yếu (sai thì ảnh hưởng lớn, hoặc vào báo cáo quan trọng), ví dụ `gia_cuoc_vnd`.
