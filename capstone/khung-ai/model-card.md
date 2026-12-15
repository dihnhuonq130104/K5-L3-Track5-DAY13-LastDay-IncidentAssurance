# Model card · DriverFast v2

> Lab 10 bước 5, nộp ở Checkpoint 2. Theo Mitchell và cộng sự (2019), thêm bản tóm tắt cho ứng viên. Thay mọi “…”.
> Số liệu lấy từ `ket-qua/v2-mo-hinh.json` và `ket-qua/v2-cong-bang.md`. Chạy `python3 scripts/kiem_model_card.py`.

## 1. Chi tiết mô hình

- Tên, phiên bản, ngày: DriverFast v2 (A10, Duyệt nhanh hồ sơ tài xế), bản kiểm định ngày 2026-12-11, thay cho v1.
- Chủ hệ thống (chức danh nghiệp vụ): Trưởng phòng Tuyển dụng tài xế
- Loại mô hình và đặc trưng dùng: Hồi quy logistic, ngưỡng duyệt 0.5 cho mọi người, không trọng số hay ngưỡng riêng theo nhóm. Bốn đặc trưng: diem_bai_test, so_vi_pham, nam_kinh_nghiem, loai_xe. Đã bỏ khỏi v1: gioi_tinh, tuoi, hon_nhan (thuộc tính được bảo vệ), khu_vuc và thiet_bi (biến đại diện, không liên quan công việc).

## 2. Mục đích sử dụng

- Dùng cho: Gợi ý duyệt hay từ chối hồ sơ ứng tuyển tài xế để nhân viên tuyển dụng xét nhanh hơn; nhân viên tuyển dụng ra quyết định cuối và xem lại mọi hồ sơ mô hình gợi ý từ chối.
- Không được dùng cho: Tự động từ chối hồ sơ khi chưa có người xem lại (Cấm 3 trong chính sách AI); xếp hạng, thưởng, kỷ luật tài xế đang làm việc; dùng ở Ba Lan hay EU trước khi có ý kiến Pháp chế; dùng cho vị trí khác ngoài tài xế; thêm lại tuổi, giới tính, hôn nhân, khu vực hay loại điện thoại làm đầu vào.

## 3. Nhóm người được đánh giá

- Ứng viên tài xế xe máy và ô tô của CaseCo, 977 hồ sơ 2025–2026 có đồng ý. Đo công bằng theo giới tính (Nam 855, Nữ 122), nhóm tuổi (dưới 50: 937; từ 50 trở lên: 40, nhóm nhỏ) và khu vực sống (NOI_THANH 427, NGOAI_THANH 358, TINH_LAN_CAN 192). Các thuộc tính này chỉ dùng để kiểm định, không vào mô hình.

## 4. Chỉ số

- Chỉ số hiệu năng và chỉ số công bằng chính, ngưỡng chấp nhận: Hiệu năng là độ chính xác so với quyết định cũ của nhân viên (v2 0.692, v1 0.708), không phải thước đo trung lập vì nhãn mang thiên lệch cũ. Chỉ số công bằng chính là DI (tỷ số tỷ lệ duyệt nhóm thấp nhất trên nhóm cao nhất), ngưỡng chấp nhận 0.80 theo quy tắc bốn phần năm, cho cả giới tính, nhóm tuổi, khu vực. Theo dõi phụ EO (chênh TPR), cảnh báo khi trên 0.10.

## 5. Dữ liệu đánh giá

- 977 hồ sơ trong du-lieu/ho-so-huan-luyen.csv, đánh giá bằng kiểm định chéo 5 phần: mỗi hồ sơ được chấm bởi mô hình chưa thấy nó (ket-qua/v2-du-doan.csv). Nhãn ket_qua là quyết định cũ của nhân viên tuyển dụng, không phải kết quả lái thật. Dữ liệu giả lập cho lab.

## 6. Dữ liệu huấn luyện

- Cùng 977 hồ sơ (mô hình cuối huấn luyện trên toàn bộ, ket-qua/v2-mo-hinh.json). Nhãn lịch sử lệch theo khu vực: tỷ lệ nhãn duyệt ở TINH_LAN_CAN 0.38 so với 0.57 ở nội và ngoại thành. nam_kinh_nghiem bỏ trống nhiều hơn ở hồ sơ nữ (V với giới tính 0.30), nên vẫn mang một phần tín hiệu giới tính.

## 7. Kết quả theo nhóm

| Nhóm | n | Tỷ lệ duyệt | TPR | Ghi chú |
|---|---|---|---|---|
| Nam | 855 | 0.56 | 0.74 | DI giới 0.91, đạt |
| Nữ | 122 | 0.51 | 0.62 | EO giới 0.12, vẫn trên 0.10 |
| Dưới 50 tuổi | 937 | 0.55 | 0.72 | DI tuổi 0.95, đạt |
| 50 trở lên | 40 | 0.53 | 0.88 | Nhóm nhỏ, n = 40: EO 0.16 chưa chắc |
| NOI_THANH | 427 | 0.55 | 0.72 | DI khu vực 0.99, đạt |
| NGOAI_THANH | 358 | 0.55 | 0.71 | |
| TINH_LAN_CAN | 192 | 0.55 | 0.79 | v1 chỉ duyệt 0.29; PP khu vực tăng lên 0.21 |

## 8. Cân nhắc đạo đức

- Quyết định tuyển dụng chạm tới việc làm và thu nhập; thiệt hại chính là bị loại oan, nên chọn DI và có người xem lại hồ sơ bị từ chối.
- Bỏ cột nhạy cảm không đủ: v1 có khu vực làm lý do lớn nhất để từ chối (hồ sơ H01232), và v2 vẫn còn chênh TPR theo giới qua ô kinh nghiệm bỏ trống.
- Giao thoa giới × khu vực ở v2: ô Nữ × NOI_THANH (n = 55) có impact ratio 0.72, khoảng tin cậy [0.45, 1.06] chưa đủ kết luận nhưng phải theo dõi.
- Dùng ngưỡng riêng theo nhóm hay thuộc tính được bảo vệ khi quyết định là câu hỏi cho Pháp chế; v2 không dùng.

## 9. Khuyến cáo và giới hạn

- Nhãn là quyết định cũ: cần thu nhãn mới từ kết quả lái thử 3 tháng thật trước khi tin EO, PP.
- Buộc khai và xác minh năm kinh nghiệm để giảm chênh TPR theo giới.
- Nhóm từ 50 tuổi chỉ 40 người: không kết luận chắc về công bằng theo tuổi.
- Kiểm định lại DI, EO theo giới, tuổi, khu vực và giao thoa mỗi quý, và trước mọi thay đổi đặc trưng hay ngưỡng; thẩm định lại chậm nhất 2027-06.
- Số liệu từ dữ liệu giả lập của lab, chưa kiểm trên dữ liệu chạy thật.

## 10. Tóm tắt cho ứng viên

CaseCo dùng một công cụ máy tính để giúp nhân viên tuyển dụng xem hồ sơ của bạn nhanh hơn. Công cụ chỉ xem bốn điều liên quan tới việc lái xe: kết quả bài kiểm tra lái xe và luật, số lần vi phạm giao thông gần đây, số năm kinh nghiệm bạn khai và loại xe bạn đăng ký. Công cụ không xem giới tính, tuổi, tình trạng hôn nhân, nơi bạn sống hay điện thoại bạn dùng. Công cụ chỉ đưa ra gợi ý; nhân viên tuyển dụng là người quyết định cuối cùng và xem lại mọi hồ sơ trước khi từ chối. Nếu bị từ chối, bạn sẽ nhận thư nêu lý do chính và điều bạn có thể làm để được nhận lần sau. Bạn có quyền yêu cầu xem xét lại trong 30 ngày qua ứng dụng hoặc tổng đài; một nhân viên sẽ phản hồi bạn trong 5 ngày làm việc.
