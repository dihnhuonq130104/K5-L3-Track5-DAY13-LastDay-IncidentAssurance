# Checkpoint 1 · Data Governance Charter · Nhóm DenHong

> Phiếu tự kiểm trước khi nộp Checkpoint 1 (20% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng trong fork của nhóm
> (fork Ngày 2, 3, 4 hoặc 5) và một câu nhóm tự đánh giá. Không còn ô "…" trước khi chạy `python3 -m labkit --checkpoint-1`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Vai trò và RACI (Ngày 2) | [Day 2 · capstone/van-hanh/raci.md](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY02-TapDoanBaChan-GovernanceCouncil/blob/main/capstone/van-hanh/raci.md), chép vào mục Vai trò của [charter-v0.md](van-hanh/charter-v0.md) | Tám quyết định, mỗi dòng đúng một A là chức danh, Data Engineering luôn là R; còn thiếu cột cho Trưởng nhóm Quản lý tài xế |
| Glossary và catalog (Ngày 3) | [Day 3 · capstone/thuat-ngu.md](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY03-BonuMotnam-MetadataCatalog/blob/main/capstone/thuat-ngu.md), [Day 3 · capstone/catalog/README.md](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY03-BonuMotnam-MetadataCatalog/blob/main/capstone/catalog/README.md) | Thuật ngữ có sự kiện, khoảng thời gian, nguồn và người duyệt; 11/11 dòng catalog đủ owner, mô tả đã duyệt và cờ dữ liệu cá nhân (đo 2/12/2026) |
| Quy tắc chất lượng, SLA, lineage cột (Ngày 4) | [Day 4 · quy-tac-cde.md](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY04-2A202603569-DinhThiHuong-DataQuality/blob/main/capstone/chat-luong/quy-tac-cde.md), [sla.csv](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY04-2A202603569-DinhThiHuong-DataQuality/blob/main/capstone/chat-luong/sla.csv), [lineage-cot.md](https://github.com/dihnhuonq130104/K5-L3-Track5-DAY04-2A202603569-DinhThiHuong-DataQuality/blob/main/capstone/chat-luong/lineage-cot.md) | 14 quy tắc chạy được trên dữ liệu thật, phủ sáu chiều, có SLA 4/24/72 giờ và hợp đồng báo trước 14 ngày |
| Phân loại trường (Ngày 5) | ngay-05/phan-loai-truong.csv | 20 trường có lớp, loại dữ liệu cá nhân và căn cứ đến điểm, khoản của NĐ 356/2025; owner là chức danh nghiệp vụ |
| Ma trận truy cập (Ngày 5) | ngay-05/ma-tran-truy-cap.csv | Mặc định từ chối, HAN_CHE có điều kiện ticket, ca và mục đích; 10 yêu cầu cho 6 CẤP, 4 TỪ CHỐI và nhóm đồng ý cả 10 |
| Lịch lưu giữ (Ngày 5) | ngay-05/lich-luu-giu.csv | Mười tập có thời hạn, căn cứ và việc khi hết hạn; năm tập có sàn luật ghi văn bản và điều; ba lệnh giữ pháp lý 2022 được tôn trọng |

## Soát chéo owner

Cùng một CDE phải có cùng owner ở mọi nơi. Ghi owner nhóm dùng cho ba CDE ở từng file.

| CDE | RACI (Ngày 2) | Catalog (Ngày 3) | owners.md (Ngày 4) | phan-loai-truong.csv (Ngày 5) | Khớp? |
|---|---|---|---|---|---|
| gia_cuoc_vnd | Trưởng khối Vận hành (A dòng «Đổi hệ số cước theo tuyến») | Trưởng khối Vận hành (bảng `chuyen_di`) | Trưởng khối Vận hành | Trưởng khối Vận hành | Khớp |
| trang_thai | Trưởng khối Vận hành (owner duy nhất của bảng chuyến đi, A dòng «Quy tắc CSKH xem chuyến đi») | Trưởng khối Vận hành (bảng `chuyen_di`) | Trưởng khối Vận hành | Không thuộc 20 trường; các trường khác của `chuyen_di` dùng Trưởng khối Vận hành | Khớp |
| tai_xe_id / hồ sơ tài xế | Chưa có cột riêng; Trưởng khối Vận hành là owner bảng chuyến đi | Trưởng nhóm Quản lý tài xế (`tai_xe_ung_dung`, `tai_xe_ho_so`, `tai_xe_thanh_toan`) | `chuyen_di.tai_xe_id`: Trưởng khối Vận hành | `tai_xe.*`: Trưởng nhóm Quản lý tài xế | Khớp một phần: cột `tai_xe_id` trong bảng chuyến thuộc Trưởng khối Vận hành, hồ sơ tài xế thuộc Trưởng nhóm Quản lý tài xế (thuộc khối Vận hành), nhưng RACI chưa ghi chức danh này |

## Điểm yếu nhất nhóm tự thấy

Hồ sơ tài xế có owner ở catalog và phân loại (Trưởng nhóm Quản lý tài xế) nhưng RACI Ngày 2 không có cột cho chức danh này. Vì vậy các quyết định về CCCD, ảnh khuôn mặt, STK và sức khỏe tài xế (đều là dữ liệu Hạn chế) chưa có dòng nào ghi ai là A. Cách sửa: thêm cột «Trưởng nhóm Quản lý tài xế» và hai dòng RACI «Cấp quyền xem hồ sơ tài xế Hạn chế» (A: Trưởng nhóm Quản lý tài xế; C: DPO; R: Data Engineering) và «Xóa ảnh căn cước, khuôn mặt hết hạn» (A: Trưởng nhóm Quản lý tài xế; C: Trưởng ban Pháp chế; R: Data Engineering), ghi rõ chức danh này báo cáo Trưởng khối Vận hành; hoàn thành trước Ngày 6. Điểm yếu thứ hai: lịch lưu giữ tính theo năm tạo nên xóa cả ảnh căn cước của tài xế đang hoạt động; cần thêm cột ngày nghỉ việc vào kho.
