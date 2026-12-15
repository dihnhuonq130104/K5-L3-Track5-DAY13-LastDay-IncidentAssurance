# Lineage tự động · sinh từ SQL

> Ví dụ hư cấu ở CaseCo. File này do `python3 scripts/lineage.py --ghi` sinh ra từ `du-lieu/sql/0*.sql`. Đừng sửa tay: sửa SQL rồi chạy lại.

```mermaid
flowchart LR
    chuyen_di --> stg_chuyen_di
    thanh_toan --> stg_thanh_toan
    stg_chuyen_di --> doanh_thu_theo_kenh
    stg_thanh_toan --> doanh_thu_theo_kenh
    doanh_thu_theo_kenh --> dashboard_doanh_thu
    dashboard_doanh_thu --> phan_bo_ngan_sach
```

| Nguồn | Đích | Tìm thấy trong |
| --- | --- | --- |
| chuyen_di | stg_chuyen_di | `du-lieu/sql/01_stg_chuyen_di.sql` |
| thanh_toan | stg_thanh_toan | `du-lieu/sql/02_stg_thanh_toan.sql` |
| stg_chuyen_di | doanh_thu_theo_kenh | `du-lieu/sql/03_doanh_thu_theo_kenh.sql` |
| stg_thanh_toan | doanh_thu_theo_kenh | `du-lieu/sql/03_doanh_thu_theo_kenh.sql` |
| doanh_thu_theo_kenh | dashboard_doanh_thu | `du-lieu/sql/04_dashboard_doanh_thu.sql` |
| dashboard_doanh_thu | phan_bo_ngan_sach | `du-lieu/sql/05_phan_bo_ngan_sach.sql` |

## Đối chiếu với catalog

- Mọi bộ dữ liệu trong lineage đều đã có dòng trong catalog.

## So với lineage vẽ tay

> Ghi ít nhất một khác biệt giữa sơ đồ này và sơ đồ vẽ tay, và vì sao công cụ không thấy (hoặc vì sao nhóm vẽ sai). Có thể ghi ở đây hoặc ở mục cuối của `lineage-doanh-thu-theo-kenh.md`.

- Cạnh `su_kien_ung_dung --> chuyen_di` có trong lineage vẽ tay nhưng không có ở đây: ứng dụng đặt xe gộp các sự kiện đặt, nhận, kết thúc thành một dòng mỗi chuyến bên ngoài `du-lieu/sql/`, nên `lineage.py` (chỉ đọc SQL) không thấy bước này.
- Công cụ cũng không thấy hai bước ngoài SQL khác: đối tác HK02 gửi số tiền theo đơn vị `nghin_VND` vào hệ thống thanh toán (nguồn của lỗi tuần 23/11), và Marketing đọc `phan_bo_ngan_sach` để ra quyết định ngân sách thật.

