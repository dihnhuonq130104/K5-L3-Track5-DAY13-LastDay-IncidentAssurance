# Đánh giá tác động · A08 Điểm an toàn lái xe (SafeScore) · capstone

> Bản rút gọn theo cấu trúc trong `du-lieu/tom-tat-danh-gia-tac-dong.md`. Thay mọi “…” bằng nội dung của nhóm.
> Mức nghiêm trọng và khả năng: 1 thấp, 2 vừa, 3 cao. Đảo ngược được: `CO`, `KHONG` hoặc `MOT_PHAN`.
> Nộp trước Checkpoint 2 (Ngày 10). Chạy `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md`.

## 1. Hệ thống và bối cảnh

- Mục đích và quyết định hệ thống đưa ra: SafeScore chấm điểm an toàn lái xe của từng tài xế từ dữ liệu phanh gấp, tăng tốc, tốc độ đo bằng app tài xế, rồi xếp hạng; điểm ảnh hưởng tới thưởng và kỷ luật. Cấp nội bộ CAP_3 (R3a: EU AI Act Phụ lục III điểm 4(b); R3b: quyết định về thu nhập, việc làm; thêm R2a, R2b). Ở Việt Nam là mức thấp theo Luật 134/2025 vì QĐ 33/2026 không có lĩnh vực việc làm. Chọn hệ thống này vì tác động tới toàn bộ tài xế, đang chạy và chưa kiểm định độc lập.
- Ai dùng kết quả, có người duyệt trước không: Chủ hệ thống là Trưởng khối Vận hành. Điểm hỗ trợ quyết định (HO_TRO): Trưởng bộ phận Vận hành tài xế xem lại nhật ký hành trình và điều chỉnh điểm khi tài xế khiếu nại; phần thưởng gắn với điểm được tính tự động.
- Ai bị ảnh hưởng, bao nhiêu người, ở đâu: Toàn bộ tài xế đang hoạt động, khoảng 42.000 người ở Việt Nam, và tài xế ở Ba Lan khi mở dịch vụ. Gián tiếp: hành khách và người đi đường (nếu điểm khuyến khích hay bỏ sót hành vi nguy hiểm). Nhóm dễ tổn thương: tài xế chạy khu vực đường xấu, ùn tắc; tài xế dùng điện thoại đời cũ; tài xế mới có ít dữ liệu.

## 2. Dùng lại từ DPIA

- Phần lấy từ DPIA Ngày 6 (luồng dữ liệu, cơ sở pháp lý, biện pháp bảo vệ dữ liệu): DPIA FaceCheck và SafeScore của Ngày 6 đã kết luận chấp nhận có điều kiện, chỉ cho hai mục đích ban đầu (chống mượn tài khoản, xét thưởng), rủi ro còn lại cao nhất là điểm an toàn sai, người ký là Trưởng khối Vận hành. Dùng lại: luồng dữ liệu cảm biến từ app tài xế về kho dữ liệu rồi tới mô hình và hệ thống thưởng, kỷ luật; cơ sở pháp lý và thông báo cho tài xế về việc thu thập dữ liệu hành trình; thời hạn lưu giữ, phân quyền truy cập theo lớp dữ liệu, giả danh hóa khi huấn luyện, quy trình yêu cầu của chủ thể. DPIA cần cập nhật nếu chưa nói rõ việc dùng dữ liệu này để kỷ luật; DPO duyệt.
- Phần DPIA không trả lời được, nên phải đánh giá thêm ở đây: điểm có đúng với hành vi lái thật không (cảm biến điện thoại, đường xấu), điểm có lệch theo khu vực, loại xe, đời điện thoại không, tài xế bị kỷ luật hay mất thưởng oan thì phát hiện và sửa thế nào, Trưởng nhóm Vận hành có thật sự xem lại hay chỉ đóng dấu, và điểm có tạo động cơ xấu (tránh phanh gấp cả khi cần phanh).

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---|---|---|
| Tài xế bị kỷ luật, khóa ca hay mất việc oan vì điểm thấp do lỗi cảm biến, điện thoại để lỏng, đường xấu chứ không do lái ẩu | Tài xế | 3 | 2 | MOT_PHAN |
| Mất thưởng tuần vì điểm tính tự động sai, lặp lại nhiều tuần mà không biết lý do | Tài xế, nhất là tài xế toàn thời gian | 2 | 3 | CO |
| Điểm lệch có hệ thống theo khu vực (ngoại thành, đường xấu, giờ ùn tắc), loại xe hay đời điện thoại, dẫn tới phân biệt gián tiếp | Tài xế ở khu vực đường xấu, tài xế dùng điện thoại cũ | 2 | 2 | MOT_PHAN |
| Tài xế tránh phanh gấp để giữ điểm kể cả khi cần phanh, hoặc điểm bỏ sót hành vi nguy hiểm thật: an toàn kém đi | Hành khách, người đi đường, tài xế | 3 | 1 | KHONG |
| Giám sát liên tục bằng cảm biến tạo áp lực, xâm phạm riêng tư, dữ liệu bị dùng ngoài mục đích an toàn | Tài xế | 2 | 2 | MOT_PHAN |

## 4. Quyền và lợi ích bị chạm tới

- Việc làm và thu nhập: không bị kỷ luật, mất thưởng chỉ vì một điểm máy tính ra mà không có người xem lại.
- Không bị phân biệt đối xử gián tiếp theo khu vực hoạt động, phương tiện hay khả năng tài chính (đời điện thoại).
- Được giải thích: biết điểm của mình, các sự kiện làm giảm điểm, và được khiếu nại có người xem lại.
- Riêng tư: dữ liệu hành trình chỉ dùng cho mục đích an toàn đã thông báo.
- An toàn của tài xế, hành khách và người đi đường.

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| 1 · Kỷ luật oan | Không kỷ luật hay khóa ca chỉ dựa vào điểm: Trưởng bộ phận Vận hành tài xế xem từng sự kiện (vị trí, video nếu có) và ghi lý do; tài xế được giải trình trước khi kỷ luật; đo tỷ lệ đảo quyết định, dưới 5% thì rà lại xem có “đóng dấu” không | Trưởng khối Vận hành |
| 2 · Mất thưởng sai | Hiển thị điểm và các sự kiện làm giảm điểm trong app mỗi tuần; nút khiếu nại, trả lời trong 3 ngày làm việc, tính lại thưởng nếu sai | Trưởng khối Vận hành |
| 3 · Lệch theo khu vực, xe, điện thoại | Kiểm định công bằng theo khu vực, loại xe, đời điện thoại, tuổi, giới trước 2027-06 và mỗi quý; hiệu chỉnh theo điều kiện đường; Nhóm Kiểm định mô hình ký báo cáo kiểm định độc lập | Trưởng phòng Rủi ro AI |
| 4 · Động cơ xấu, bỏ sót nguy hiểm | Đối chiếu điểm với dữ liệu tai nạn, khiếu nại an toàn của khách; không phạt phanh gấp khi có dấu hiệu tránh va chạm; kế hoạch giám sát sau triển khai (EV-GS) có ngưỡng và hành động | Trưởng khối Vận hành |
| 5 · Giám sát, riêng tư | Chỉ thu dữ liệu khi tài xế đang trong ca; giới hạn mục đích là an toàn; DPIA cập nhật, DPO duyệt; ghi nhật ký truy cập, kiểm toán hằng năm | Cán bộ bảo vệ dữ liệu cá nhân (DPO) |

## 6. Rủi ro còn lại và đề xuất

- Rủi ro còn lại sau biện pháp: Cảm biến điện thoại vẫn có sai số không loại hết, và người xem lại vẫn có thể dựa quá nhiều vào điểm. Rủi ro này chấp nhận được khi có kiểm định độc lập, khiếu nại có hiệu lực và theo dõi tỷ lệ đảo quyết định.
- Đề xuất: CHAP_NHAN_CO_DIEU_KIEN
- Điều kiện hoặc lý do: (1) Nhóm Kiểm định mô hình hoàn thành kiểm định độc lập và kiểm định công bằng trước 2027-06; nếu không, Ủy ban xét tạm dừng phần thưởng, kỷ luật gắn với điểm. (2) Ngay lập tức: không kỷ luật nào chỉ dựa vào điểm, và mở kênh khiếu nại trong app. (3) Chưa dùng ở Ba Lan cho đến khi có ý kiến Pháp chế về nghĩa vụ theo EU AI Act. (4) Thẩm định lại 2027-06. Ủy ban Quản trị AI ký chấp nhận rủi ro còn lại, DPO đồng ký.
