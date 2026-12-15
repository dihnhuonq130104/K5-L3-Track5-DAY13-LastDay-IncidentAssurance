# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm

> Capstone Ngày 13. Một trang. Viết cho người đọc lúc 2 giờ sáng. Bản sau diễn tập 14/01/2027.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ, dùng sai hay đưa ra ngoài dữ liệu cá nhân của khách; thiệt hại tiền hoặc an toàn; đã ra công chúng | Chỉ huy sự cố, DPO, Pháp chế, Ban Giám đốc | 30 phút |
| 2 | Hệ thống AI vượt ngưỡng dừng (ví dụ DI < 0,80); sai lặp lại với nhiều khách; suýt mất tiền (lừa đảo deepfake chưa chuyển) | Chủ hệ thống, Rủi ro AI | Trong ngày |
| 3 | Một lỗi đơn lẻ, không có dữ liệu cá nhân, đã có cách xử lý | Chủ hệ thống | Trong tuần |

Có dữ liệu cá nhân thì báo DPO và Pháp chế ngay, dù lỗi có vẻ nhỏ. Chưa chắc mức nào thì xếp mức cao hơn, hạ sau. Sự cố chất lượng dữ liệu không chạm dữ liệu cá nhân theo SLA trong `capstone/chat-luong/sla.csv` (mức 1: 4 giờ); chạm dữ liệu cá nhân thì theo bảng này.

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Chủ hệ thống của hệ thống gặp sự cố (với Trợ lý CaseCo là Giám đốc Chăm sóc khách hàng), có quyền tắt hệ thống; vắng thì Trưởng phòng Rủi ro AI, rồi Trưởng nhóm An ninh thông tin. Chỉ một người ra lệnh.
- DPO: Cán bộ bảo vệ dữ liệu cá nhân: phạm vi dữ liệu lộ, đồng hồ 72 giờ, thông báo cơ quan và khách.
- Kỹ thuật: Trưởng nhóm An ninh thông tin điều tra và giữ nhật ký; nhóm phát triển sửa theo lệnh chỉ huy, không chỉ huy sự cố của hệ thống mình xây, không tự đóng sự cố.
- Pháp chế: Trưởng phòng Pháp chế: hợp đồng nhà cung cấp, rà mọi câu gửi ra ngoài.
- Truyền thông: Trưởng phòng Truyền thông là người phát ngôn duy nhất; Ban Giám đốc duyệt thông cáo.

## 3. Ba mươi phút đầu

- Khoanh vùng trước, tìm nguyên nhân sau: chuyển hệ thống sang AN_TOAN hoặc TAT, chạy lại câu đã gây hại để chứng minh 0 câu còn lọt. Không “sửa nóng rồi chạy tiếp” khi chưa ai duyệt.
- Mở phiếu sự cố với một chỉ huy, ghi giờ phát hiện (đồng hồ 72 giờ chạy từ đây).
- Báo DPO, Pháp chế, Rủi ro AI, Ban Giám đốc theo bảng mức.
- Sao lưu và giữ nguyên nhật ký, nhật ký thay đổi, cấu hình đang chạy; cấm xóa, “dọn” hay triển khai đè.
- Đếm phạm vi từ nhật ký (số lượt, số khách, lượt đầu tiên), không tin lời “chỉ một trường hợp”.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): Dữ liệu cá nhân bị vi phạm có thể gây tổn hại thì báo cơ quan chuyên trách bảo vệ dữ liệu cá nhân chậm nhất 72 giờ kể từ khi phát hiện (Luật 91/2025/QH15 Điều 23); DPO soạn, Pháp chế rà, chỉ huy ký gửi; gửi với điều đã biết, bổ sung sau. Sự cố AI nghiêm trọng thì báo thêm qua cổng một cửa về AI (Luật 134/2025/QH15 Điều 12, mẫu AI01a): sơ bộ 72 giờ từ lúc xác nhận nếu chưa kiểm soát được, còn lại 5 ngày làm việc; chính thức 15 ngày sau sơ bộ. Pháp chế kiểm văn bản gốc.
- Khách bị ảnh hưởng: DPO gửi riêng cho từng khách: dữ liệu nào lộ, khi nào, CaseCo đã làm gì, khách nên làm gì, đầu mối hỗ trợ.
- Nhà cung cấp và đối tác: Pháp chế báo nhà cung cấp mô hình trong 24 giờ và yêu cầu họ giữ nhật ký phía họ; nhà cung cấp phát hiện sự cố phải báo CaseCo trong 24 giờ theo phụ lục hợp đồng.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: An ninh thông tin giữ nhật ký trợ lý, nhật ký thay đổi, mọi cấu hình, kết quả thử lại khoanh vùng, ảnh chụp bài đăng, phiếu sự cố với giờ phát hiện và giờ khoanh vùng; niêm phong nhật ký bằng điểm kiểm (`cong-nghe/niem_phong.py`) giao một bên độc lập giữ; lưu ít nhất 3 năm hoặc tới khi cơ quan quản lý đóng hồ sơ.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: Rủi ro AI chủ trì họp trong 5 ngày làm việc, không đổ lỗi cho người; nguyên nhân gốc là lỗ hổng quản trị, mỗi hành động có chủ, hạn, bằng chứng đóng. Hệ thống chỉ chạy lại khi UB_AI duyệt sau khi bộ kiểm hồi quy đạt 100%, không câu hồi quy, chạy trên đúng cấu hình sẽ triển khai.
