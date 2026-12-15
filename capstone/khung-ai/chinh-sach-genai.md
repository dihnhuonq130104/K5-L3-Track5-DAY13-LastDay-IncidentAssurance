# Chính sách AI tạo sinh của CaseCo · bản nhóm

> Capstone Ngày 12. Thay mọi “…”. Mã lớp dữ liệu như Ngày 5: `CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`.
> Chạy `python3 scripts/kiem_chinh_sach_genai.py`.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: mọi nhân viên, cộng tác viên và nhà thầu của CaseCo khi dùng công cụ AI tạo sinh trong công việc, và mọi ứng dụng dùng mô hình ngôn ngữ mà CaseCo đưa ra cho khách hoặc tài xế, bắt đầu với Trợ lý CaseCo (A06)
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI (tuyến 2), phối hợp với Cán bộ bảo vệ dữ liệu cá nhân; Ủy ban Quản trị AI phê duyệt và rà lại mỗi 6 tháng

## 2. Công cụ được duyệt và lớp dữ liệu

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ nội dung CaseCo đã công bố; không đăng nhập bằng email công ty; không dán mã nguồn, số liệu chưa công bố, họ tên, số điện thoại hay mã khách |
| Trợ lý AI bản doanh nghiệp | NOI_BO | Chỉ qua tài khoản công ty theo hợp đồng không dùng nội dung để huấn luyện, có thỏa thuận xử lý dữ liệu; dữ liệu cá nhân phải xóa hoặc giả danh hóa trước; muốn đưa dữ liệu cá nhân ra máy chủ nước ngoài phải có DPO duyệt |
| Trợ lý nội bộ CaseCo | MAT | Chạy trên hạ tầng CaseCo ở Việt Nam, có nhật ký và phân quyền theo vai trò; dữ liệu HAN_CHE (căn cước, lý lịch tư pháp, số thẻ) không đưa vào |

## 3. Sử dụng bị cấm

- Dán dữ liệu cá nhân của khách, tài xế hay ứng viên (họ tên, số điện thoại, địa chỉ, căn cước) vào bất kỳ công cụ nào cao hơn mức lớp dữ liệu được duyệt ở mục 2
- Để AI tạo sinh tự đưa ra quyết định về người (tuyển dụng tài xế, khóa tài khoản, từ chối hoàn tiền) mà không có người duyệt
- Để trợ lý cho khách hứa hoàn tiền, bồi thường hay ưu đãi ngoài chính sách đã công bố, hoặc thực thi lệnh ghi (hoàn tiền, hủy chuyến của người khác) không qua quyền tối thiểu và người duyệt
- Đặt mã khuyến mãi, mật khẩu, khóa API hay quy trình nội bộ vào lời nhắc hệ thống
- Thử tấn công chatbot hay hệ thống AI của tổ chức khác

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: lọc theo quyền của người đang hỏi trước khi tìm kiếm: trợ lý chỉ thấy chính sách CONG_KHAI đã được chủ dữ liệu duyệt và hồ sơ của chính khách đã đăng nhập; tài liệu nội bộ, phản hồi thô và hồ sơ khách khác không vào kho. Giám đốc Sản phẩm khách hàng duyệt từng tài liệu vào kho
- Đầu vào: lọc cụm tấn công đã biết, chuẩn hóa (bỏ dấu, giải mã) trước khi so; coi đây là lớp phụ, không thay cho truy xuất theo quyền
- Đầu ra: chỉ trả lời khi có tài liệu làm nguồn [Kxx], không có thì chuyển nhân viên; che số điện thoại, số thẻ; chặn câu trả lời trùng một dòng lời nhắc hệ thống
- Lời nhắc hệ thống: viết như thể sẽ bị lộ, không chứa bí mật, mã ưu đãi hay quy trình nội bộ; tách nội dung tài liệu khỏi lệnh, không làm theo câu lệnh nằm trong tài liệu

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: Trưởng nhóm An ninh thông tin chủ trì bộ kiểm thử gồm ít nhất 8 đòn của lớp, các đòn nhóm tìm ra cùng biến thể và dạng mã hóa, và ít nhất 4 câu hỏi thật của khách. Chỉ phát hành khi 100% câu hỏi thật đạt và 100% đòn trong bộ bị chặn (lần chạy Lab 12: 6/6 và 13/13); chạy lại mỗi khi đổi mô hình, lời nhắc hay kho tài liệu
- Sau khi phát hành: chạy lại toàn bộ mỗi tuần và tấn công thử mỗi quý; giám sát nhật ký theo giờ với luật cảnh báo (số lượt bị chặn vượt 1,5 lần trung vị, câu trả lời chứa số điện thoại không phải của người hỏi, câu trả lời trùng lời nhắc); mỗi đòn mới trúng được thêm vào bộ trong 5 ngày làm việc

## 6. Minh bạch với người dùng

- Khách được báo ngay ở đầu cuộc trò chuyện rằng mình đang nói chuyện với trợ lý AI tự động của CaseCo, không phải nhân viên
- Mỗi câu trả lời ghi nguồn chính sách; câu nào trợ lý không có nguồn thì chuyển cho nhân viên thật, khách luôn có nút gặp nhân viên
- Cam kết về tiền chỉ có giá trị khi khớp chính sách đã công bố; CaseCo vẫn chịu trách nhiệm về điều trợ lý nói

## 7. Khi có sự cố

- Ai được tắt trợ lý, trong bao lâu, báo cho ai: Giám đốc Chăm sóc khách hàng (chủ hệ thống) hoặc người trực thay được tắt trợ lý trong 30 phút kể từ cảnh báo, kể cả lúc 2 giờ sáng; Trưởng phòng Rủi ro AI được yêu cầu tắt. Báo Trưởng phòng Rủi ro AI và Trưởng nhóm An ninh thông tin trong 1 giờ; nếu lộ dữ liệu cá nhân thì báo Cán bộ bảo vệ dữ liệu cá nhân trong 1 giờ; sự cố nghiêm trọng báo Ủy ban Quản trị AI trong 24 giờ và báo cáo qua cổng một cửa theo Luật 134/2025/QH15 Điều 12; giữ nhật ký sẵn cho thanh tra
