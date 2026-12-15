# Chính sách AI của CaseCo · bản phác thảo

> Một đến hai trang. Thay mọi “…” bằng nội dung của nhóm, mỗi mục vài gạch đầu dòng. Khung và câu hỏi của từng mục: `du-lieu/khung-chinh-sach-ai.md`.
> Bắt đầu từ ba mục cấm nhóm viết ở chu trình 2. Chạy `python3 scripts/kiem_so_dang_ky.py`.

## 1. Mục đích và phạm vi

- Chính sách này đặt các yêu cầu tối thiểu để CaseCo xây, mua và dùng AI an toàn, công bằng và đúng luật ở mọi thị trường (Việt Nam, và EU khi mở ở Ba Lan).
- Áp dụng cho: hệ thống AI CaseCo tự xây; hệ thống, mô hình, API AI mua của bên thứ ba; công cụ AI công cộng nhân viên dùng trong công việc (chỉ được dán dữ liệu theo quy tắc phân loại dữ liệu Ngày 5).
- “Hệ thống AI” ở đây là hệ thống dùng máy học hay mô hình suy luận từ dữ liệu để tạo dự báo, đề xuất, nội dung hay quyết định ảnh hưởng tới người hoặc tới vận hành, theo nghĩa của EU AI Act Điều 3 và Luật 134/2025. Quy tắc cố định viết tay (như khóa tài khoản sau 5 lần sai mật khẩu, thưởng đủ 40 chuyến) không phải AI, nhưng vẫn theo quản trị dữ liệu chung.

## 2. Nguyên tắc

- Con người chịu trách nhiệm: mỗi hệ thống có một chủ hệ thống là chức danh nghiệp vụ, ghi trong sổ; không có chủ thì không chạy.
- Công bằng: hệ thống cấp 3 có kiểm định công bằng theo nhóm người (giới, tuổi, khu vực) trước khi chạy và mỗi năm; chênh tỷ lệ kết quả giữa các nhóm vượt ngưỡng do Ủy ban đặt thì phải giải trình hoặc sửa.
- Con người xem lại quyết định quan trọng: không có quyết định khóa tài khoản, từ chối hồ sơ, cắt thưởng nào chỉ do máy (xem Cấm 3).
- Minh bạch: người dùng, tài xế được báo khi đang tương tác với AI hay thấy nội dung, mục tiêu do AI tạo; tài xế được biết lý do và có kênh khiếu nại.
- Bằng chứng trước phê duyệt: không phê duyệt dựa trên niềm tin; người kiểm định độc lập với người xây.
- Riêng tư từ thiết kế: hệ thống xử lý dữ liệu cá nhân có DPIA được DPO duyệt.

## 3. Vai trò

- Tuyến 1: chủ hệ thống (giám đốc nghiệp vụ dùng kết quả, ví dụ Trưởng khối Vận hành cho SafeScore, Trưởng phòng Tuyển dụng tài xế cho DriverFast) sở hữu rủi ro; Nhóm Khoa học dữ liệu (dưới CTO) xây, vận hành mô hình và viết tài liệu kỹ thuật.
- Tuyến 2: Phòng Rủi ro AI (dưới CRO) giữ chính sách, sổ đăng ký, phân cấp, phê duyệt cấp 2 và thách thức; Nhóm Kiểm định mô hình (dưới CRO, không dưới CTO) kiểm định độc lập và ký báo cáo, không phê duyệt; DPO (dưới Giám đốc Pháp chế) đồng phê duyệt khi có dữ liệu cá nhân; Pháp chế cho ý kiến về luật áp dụng.
- Tuyến 3: Kiểm toán nội bộ kiểm toán cả tuyến 1 và tuyến 2, báo cáo Ủy ban Kiểm toán thuộc HĐQT.
- Quản trị: Ủy ban Quản trị AI (Chủ tịch là Giám đốc Rủi ro) phê duyệt hệ thống cấp 3 và chính sách này; HĐQT qua Ủy ban Kiểm toán nhận báo cáo quý về hệ thống cấp 3 và kết quả kiểm toán.

## 4. Phân cấp rủi ro

- Mọi hệ thống được xếp một cấp nội bộ theo `du-lieu/quy-tac-phan-cap.md`, xét từ cao xuống, ghi mọi quy tắc khớp: CAM (R0), CAP_3 (R3a rủi ro cao theo EU AI Act hay QĐ 33/2026; R3b quyết định về việc làm, thu nhập, tài khoản của một người; R3c sinh trắc), CAP_2 (R2a dữ liệu cá nhân, R2b tương tác hay nội dung AI cho khách, tài xế, R2c bên thứ ba), CAP_1 (R1).
- Cấp nội bộ chặt hơn luật Việt Nam: SafeScore, DriverFast, Phát hiện gian lận ở Việt Nam là mức “thấp” theo Luật 134/2025 nhưng vẫn là CAP_3 vì R3a (bậc EU) và R3b.
- Sổ hiện có 11 hệ thống AI: 4 CAP_3 (A05, A08, A10, A11), 7 CAP_2 (A01, A03, A06 và bốn công cụ shadow AI A12–A15), 0 CAP_1.

## 5. Phê duyệt và bằng chứng

- CAP_3: Ủy ban Quản trị AI phê duyệt sau khi Nhóm Kiểm định ký báo cáo kiểm định; thêm DPO nếu có dữ liệu cá nhân. Bằng chứng tối thiểu: EV-HS, EV-AIIA, EV-DS, EV-KD, EV-MC, EV-GS, EV-CN, EV-PC; thêm EV-DPIA nếu có dữ liệu cá nhân, EV-NCC nếu dùng bên thứ ba; CaseCo yêu cầu thêm EV-CB cho hệ thống ra quyết định về người.
- CAP_2: Trưởng phòng Rủi ro AI phê duyệt, thêm DPO nếu R2a. Bằng chứng: EV-HS, EV-TDG; thêm EV-DPIA (R2a), EV-MB (R2b), EV-NCC (R2c).
- CAP_1: chủ hệ thống tự phê duyệt với EV-HS, EV-TDG và chịu trách nhiệm.
- Tách nhiệm vụ: chủ hệ thống không tự phê duyệt cấp 2, cấp 3; Nhóm Kiểm định không phê duyệt; thiếu bằng chứng thì trả lại, ghi rõ thiếu gì, ai nộp, trước ngày nào.

## 6. Sử dụng bị cấm

- Cấm 1: Không dùng bản ghi âm tổng đài, giọng nói, ảnh khuôn mặt hay dữ liệu sinh trắc khác của tài xế, nhân viên để suy luận cảm xúc, thái độ, mức hài lòng rồi dùng trong điều phối cuốc, thưởng, kỷ luật (ngoại lệ: phát hiện buồn ngủ vì an toàn, Ủy ban duyệt riêng). Kiểm ở phiếu tiếp nhận (sinh trắc = CO), danh sách đầu vào khi kiểm định, nhật ký truy cập kho ghi âm.
- Cấm 2: Không dùng dân tộc, tôn giáo, quốc tịch hay biến thay thế (quê quán, họ, mã tỉnh trong CCCD) trong bất kỳ mô hình nào quyết định về tài xế, ứng viên, khách hàng. Kiểm bằng đối chiếu danh sách biến trước mỗi phát hành và kiểm toán hằng năm.
- Cấm 3: Không dùng điểm mô hình để tự động khóa tài khoản, từ chối hồ sơ hay cắt thưởng tài xế khi chưa có người có thẩm quyền xem lại trong 24 giờ và chưa báo lý do cùng kênh khiếu nại. Kiểm bằng EV-CN và lấy mẫu nhật ký mỗi quý.
- Ngoài ra CaseCo áp dụng toàn bộ danh sách CM1–CM5 trong quy tắc tiếp nhận (gồm chấm điểm từ mạng xã hội, danh bạ; thu thập khuôn mặt không chọn lọc; thao túng tài xế nhận cuốc khi đã quá giờ lái an toàn). Đề xuất khớp một mục bị từ chối ngay ở tiếp nhận (ví dụ GiongNoi, Lab 9).

## 7. Sổ đăng ký và tiếp nhận

- Mọi hệ thống AI mới, và mọi thay đổi mục đích, phiên bản lớn hay thị trường của hệ thống cũ, phải nộp phiếu tiếp nhận cho Phòng Rủi ro AI trước khi xây hay mua.
- Phòng Rủi ro AI giữ sổ đăng ký AI (`capstone/khung-ai/so-dang-ky-ai.csv`); trường bắt buộc: mã, hệ thống, mục đích, chủ hệ thống, bậc EU, mức VN, cấp nội bộ, quy tắc, người phê duyệt, trạng thái, kiểm định gần nhất, tháng thẩm định lại. Đề xuất bị từ chối vẫn ghi để lần sau nhận ra.
- Bốn công cụ shadow AI tìm ra ở Ngày 7 (A12 trợ lý lập trình, A13 ChatMau, A14 trình dịch, A15 ghi biên bản họp) đã vào sổ ở trạng thái TAM_DUNG; mỗi bộ phận dùng phải nộp phiếu tiếp nhận và qua phê duyệt cấp 2 (có DPO khi dán dữ liệu cá nhân, có đánh giá nhà cung cấp) trước khi dùng lại.
- Sổ dùng chung danh mục và owner với danh mục dữ liệu của Hội đồng quản trị dữ liệu (Ngày 2), để một hệ thống không phải xin hai lần.
- Sổ cập nhật trong 5 ngày làm việc sau mỗi quyết định phê duyệt; mỗi quý Phòng Rủi ro AI đối chiếu sổ với nhật ký triển khai production.

## 8. Giám sát, thẩm định lại, ngoại lệ

- Thẩm định lại: CAP_3 sau tối đa 12 tháng chạy, CAP_2 sau 24 tháng, CAP_1 khi đổi mục đích; mọi cấp thẩm định lại khi đổi mục đích, đổi phiên bản mô hình hay mở thị trường mới.
- Hệ thống cấp 3 đang chạy mà chưa kiểm định độc lập (A05, A08, A10, A11) phải được Nhóm Kiểm định kiểm định xong trước 2027-06, trước hạn nghĩa vụ rủi ro cao của EU; đến hạn chưa xong thì Ủy ban xét tạm dừng.
- Giám sát sau triển khai theo EV-GS: mỗi hệ thống cấp 3 có chỉ số, ngưỡng và hành động (ví dụ tỷ lệ đảo quyết định, chênh lệch theo nhóm, khiếu nại); sự cố nghiêm trọng báo Phòng Rủi ro AI trong 24 giờ để kịp hạn báo cáo theo NĐ 142/2026.
- Ngoại lệ: chỉ Ủy ban Quản trị AI cấp, có thời hạn tối đa 6 tháng, có lý do và biện pháp bù, ghi vào sổ đăng ký; không cấp ngoại lệ cho sử dụng bị cấm.

## 9. Chủ sở hữu chính sách

- Chủ sở hữu: Giám đốc Rủi ro (CRO); Phòng Rủi ro AI soạn và cập nhật.
- Phê duyệt: Ủy ban Quản trị AI thông qua; báo cáo HĐQT qua Ủy ban Kiểm toán.
- Rà soát mỗi năm một lần hoặc khi luật thay đổi; lần rà soát tiếp theo: 2027-12. Câu hỏi còn mở gửi Pháp chế: nghĩa vụ của CaseCo theo EU AI Act khi là nhà cung cấp ở Ba Lan; quyết định tự động về ứng viên, tài xế ở EU.
