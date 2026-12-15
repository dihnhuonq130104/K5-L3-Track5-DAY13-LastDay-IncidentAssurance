# Lineage · Doanh thu theo kênh

> Ví dụ hư cấu ở CaseCo. Owner của lineage này là owner của bảng doanh thu theo kênh (ghi trong `README.md`): Trưởng khối Tài chính. Vẽ tay ở Lab 3, rồi so với `lineage-tu-dong.md` do `scripts/lineage.py --ghi` sinh ra.

Mọi tên trong sơ đồ phải có một dòng trong catalog (`README.md`).

```mermaid
flowchart LR
    su_kien_ung_dung --> chuyen_di
    chuyen_di --> stg_chuyen_di
    thanh_toan --> stg_thanh_toan
    stg_chuyen_di --> doanh_thu_theo_kenh
    stg_thanh_toan --> doanh_thu_theo_kenh
    doanh_thu_theo_kenh --> dashboard_doanh_thu
    dashboard_doanh_thu --> phan_bo_ngan_sach
```

| Bước | Bộ dữ liệu | Phép biến đổi | Có thể làm đổi con số? | Đổi thì ai phải được báo |
| --- | --- | --- | --- | --- |
| 0 | chuyen_di | Ứng dụng gộp sự kiện trong `su_kien_ung_dung` thành một dòng mỗi chuyến, gắn giá cước (ngoài SQL) | Có | Trưởng khối Vận hành, Steward dữ liệu chuyến đi |
| 1 | stg_chuyen_di | `01_stg_chuyen_di.sql`: giữ chuyến `trang_thai = 'hoan_thanh'` | Có (đổi số chuyến) | Trưởng khối Vận hành, Trưởng khối Tài chính |
| 2 | stg_thanh_toan | `02_stg_thanh_toan.sql`: giữ thanh toán `thanh_cong`; giữ cột `don_vi` nhưng không quy đổi | Có (đổi số tiền) | Trưởng khối Tài chính, Steward dữ liệu doanh thu |
| 3 | doanh_thu_theo_kenh | `03_doanh_thu_theo_kenh.sql`: LEFT JOIN chuyến với thanh toán, `SUM(so_tien)` theo ngày, kênh | Có: đây là chỗ lỗi `nghin_VND` lọt vào doanh thu | Trưởng khối Tài chính, Trưởng Marketing, Trưởng nhóm Phân tích kinh doanh |
| 4 | dashboard_doanh_thu | `04_dashboard_doanh_thu.sql`: gộp theo tuần, tính % so tuần trước | Không đổi tổng, chỉ gộp | Tổng giám đốc, Trưởng Marketing |
| 5 | phan_bo_ngan_sach | `05_phan_bo_ngan_sach.sql`: chia % ngân sách theo doanh thu tuần mới nhất | Có (đổi tỷ lệ ngân sách) | Trưởng Marketing |

## Phân tích tác động

Nếu `thanh_toan` đổi, theo lineage của nhóm, các bộ dữ liệu bị ảnh hưởng: `stg_thanh_toan`, `doanh_thu_theo_kenh`, `dashboard_doanh_thu`, `phan_bo_ngan_sach`.

Người phải được báo trước: Trưởng khối Tài chính (owner bảng doanh thu theo kênh), Trưởng Marketing (dùng `phan_bo_ngan_sach` để chia ngân sách), Steward dữ liệu doanh thu.

## Kết quả của mảng kỹ thuật

- Hai kênh có một tuần giảm khoảng 18%: `doanh_nghiep` tuần 16/11 (−18,4%) và `doi_tac` tuần 23/11 (−18,9%).
- `doi_tac` tuần 23/11 là **lỗi dữ liệu**: 67 thanh toán của đối tác HK02 trong `thanh_toan` ghi `don_vi = 'nghin_VND'` (so_tien trung bình ~135). Bước 02 không quy đổi, bước 03 cộng thẳng `SUM(so_tien)` nên chỉ cộng 9.025 thay vì ~9.025.000 đồng. Quy đổi đúng: ~43,5 triệu (+2,3%), số chuyến vẫn tăng 280 → 294.
- `doanh_nghiep` tuần 16/11 là **dao động thật**: toàn bộ thanh toán là VND, số chuyến giảm 205 → 172, doanh thu mỗi chuyến ổn định ~149 nghìn.
- Bằng chứng: `SELECT c.kenh, date(c.ket_thuc_luc,'weekday 0','-6 days') AS tuan, t.don_vi, COUNT(*), AVG(t.so_tien), SUM(t.so_tien) FROM chuyen_di c JOIN thanh_toan t ON t.chuyen_id = c.chuyen_id WHERE t.trang_thai = 'thanh_cong' GROUP BY 1,2,3;`

## So với lineage tự động

> Sau khi chạy `python3 scripts/lineage.py --ghi`, ghi ít nhất một điểm khác giữa sơ đồ vẽ tay ở trên
> và `lineage-tu-dong.md`, và vì sao công cụ không thấy (hoặc vì sao nhóm vẽ sai).

- Cạnh `su_kien_ung_dung --> chuyen_di` có trong bản vẽ tay nhưng không có trong lineage tự động: bước gộp sự kiện thành chuyến do ứng dụng làm, không nằm trong `du-lieu/sql/`, nên `lineage.py` (chỉ đọc SQL) không thấy.
- Lineage tự động cũng không thấy việc đối tác HK02 đổi đơn vị gửi vào hệ thống thanh toán, và bước Marketing đọc `phan_bo_ngan_sach` để ra quyết định ngân sách thật.
