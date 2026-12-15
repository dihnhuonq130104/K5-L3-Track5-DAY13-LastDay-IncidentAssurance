# Quyết định 0002 · Dùng dữ liệu chuyến đi cho SMS khuyến mãi theo tuyến

- Hồ sơ: MKT-07 · Phần A
- Ngày họp: 2026-12-01
- Tầng: owner
- Kết quả: Chấp thuận có điều kiện
- Quyết định: Marketing được gửi SMS khuyến mãi cho khách đi tuyến lặp lại, chỉ gửi cho khách đã bật "đồng ý nhận khuyến mãi". Danh sách gửi là phân khúc tạo trong công cụ SMS, không xuất bảng thô. Gửi sớm nhất từ 15/12/2026, sau khi đủ điều kiện 1–5.
- A (người ký, một chức danh): Trưởng khối Vận hành
- R: Trưởng Marketing, Trưởng Data Engineering
- C: DPO, Steward dữ liệu chuyến đi, Chủ tịch hội đồng dữ liệu
- I: Văn phòng governance
- Căn cứ pháp lý: Luật 91/2025/QH15 Điều 9 khoản 2: sự đồng ý chỉ có hiệu lực khi chủ thể biết rõ loại dữ liệu và mục đích xử lý. Dùng điểm đón, điểm trả, giờ đi để chọn người nhận khuyến mãi là mục đích mới, nên chỉ được dùng dữ liệu của khách đã đồng ý, và nội dung đồng ý phải nêu mục đích này. Điều 21 khoản 1: CaseCo là bên kiểm soát, phải lập hồ sơ đánh giá tác động và gửi cơ quan chuyên trách trong 60 ngày kể từ ngày đầu xử lý. Điều 31 khoản 3 điểm b: điểm đón, trả là dữ liệu vị trí, nền tảng ứng dụng phải thông báo cho người dùng về việc sử dụng. Lịch sử chuyến đi có thuộc dữ liệu nhạy cảm theo Nghị định 356/2025/NĐ-CP hay không: chưa xác định, DPO trả lời theo điều kiện 3.
- Ngày xem lại: 15/1/2027

## Vì sao ở tầng này

Quy chế hội đồng: dùng dữ liệu trong công ty do owner của mảng quyết, hội đồng cho ý kiến. Đối chiếu bốn tín hiệu leo thang:

- **Chạm hơn một owner: không.** Dữ liệu chuyến đi chỉ có một owner là trưởng khối Vận hành. Marketing là consumer, không phải owner thứ hai.
- **Dữ liệu rời công ty: không.** Data Engineering tạo phân khúc ngay trong công cụ SMS, không xuất bảng thô, không gửi cho bên ngoài.
- **Rủi ro pháp lý: có, nhưng xử lý được trong quyền owner.** Đổi mục đích dùng dữ liệu thì cần sự đồng ý và hồ sơ đánh giá tác động. Điều kiện 1–3 xử lý phần này, DPO là C. Nếu DPO kết luận đây là dữ liệu nhạy cảm, hồ sơ chuyển lên hội đồng.
- **Cần ngân sách hoặc đổi ưu tiên: không.** Data Engineering làm trong khoảng 3 ngày, không cần ngân sách mới.

## Điều kiện

1. Trưởng Data Engineering tạo phân khúc trong công cụ SMS, chỉ gồm khách có trường "đồng ý nhận khuyến mãi" đang bật; công cụ SMS chỉ nhận số điện thoại và nhãn phân khúc, không xuất bảng thô điểm đón, điểm trả, giờ đi cho Marketing. Steward kiểm 200 bản ghi mẫu, ngưỡng 0 khách chưa đồng ý, xong trước 12/12/2026.
2. DPO xác minh sự đồng ý hợp lệ: đối chiếu nội dung màn hình đồng ý với Điều 9 khoản 2 và lập hồ sơ đánh giá tác động theo Điều 21, ký xác nhận bằng văn bản trước 14/12/2026. Chưa có xác nhận thì không gửi tin nào.
3. DPO trả lời bằng văn bản trước 14/12/2026: lịch sử chuyến đi có thuộc danh mục dữ liệu nhạy cảm theo Nghị định 356/2025 không. Nếu có, dừng triển khai và văn phòng governance đưa hồ sơ vào phiên hội đồng kế tiếp.
4. Trưởng Data Engineering chuẩn hoá số điện thoại về E.164 theo quy tắc của steward; số không chuẩn hoá được thì loại khỏi danh sách gửi (hiện 7% số sai định dạng). Steward kiểm, ngưỡng 0% số sai định dạng trong danh sách gửi, xong trước 12/12/2026.
5. Trưởng Marketing đặt nút từ chối nhận một bước trong mỗi tin. Trước mỗi đợt gửi, từ 15/12/2026, Trưởng Data Engineering cập nhật danh sách khách đã từ chối hoặc rút đồng ý và loại họ khỏi phân khúc; ngưỡng 0 khách đã từ chối vẫn nhận tin. Nội dung tin không nêu điểm đón, điểm trả hay địa chỉ; mỗi khách tối đa 2 tin mỗi tháng; DPO duyệt mẫu tin trước 14/12/2026.
6. Trưởng Marketing báo số khiếu nại về tin nhắn khuyến mãi cho trưởng khối Vận hành mỗi thứ Hai. Quá 10 khiếu nại trong một tuần (mốc tháng trước: 40 khiếu nại một tháng), trưởng khối Vận hành dừng chiến dịch trong 24 giờ.

## Bối cảnh

Trưởng Marketing đề xuất dùng điểm đón, điểm trả, giờ đi và số điện thoại để gửi SMS khuyến mãi cho khách đi tuyến lặp lại, mục tiêu tăng 10% chuyến lặp lại trong quý I/2027, muốn triển khai từ 15/12.

- **Steward:** 7% số điện thoại sai định dạng. Trường "đồng ý nhận khuyến mãi" chỉ có từ 3/2026, khoảng 55% hành khách đã bật. Điểm đón và trả lặp lại có thể lộ địa chỉ nhà và nơi làm việc. Chủ tịch hỏi nếu chỉ gửi cho 55% khách đã đồng ý thì sao. Steward trả lời rủi ro giảm đáng kể, nhưng vẫn cần xác minh đồng ý hợp lệ, xử lý số sai định dạng, giới hạn dữ liệu sử dụng và cập nhật trạng thái rút đồng ý; đề xuất chấp thuận có điều kiện.
- **DPO:** dùng dữ liệu cho mục đích mới thì phải thông báo và có sự đồng ý của hành khách; cần hồ sơ đánh giá tác động; chưa kiểm tra lịch sử chuyến đi có thuộc dữ liệu nhạy cảm không.
- **Trưởng Data Engineering:** là custodian, không có quyền quyết, chỉ thực thi quyết định đã ký. Không xuất bảng thô mà tạo phân khúc ngay trong công cụ SMS, lọc được riêng khách đã đồng ý; mất khoảng 3 ngày kể từ khi có quyết định chính thức. Chuẩn hoá số sai định dạng chỉ mất vài giờ.
- **Trưởng khối Vận hành (owner):** ủng hộ tăng trưởng nhưng không gánh rủi ro thay Marketing; tháng trước có 40 khiếu nại về tin nhắn quảng cáo không mong muốn. Đề nghị tách hồ sơ làm hai phần. Đồng ý Phần A nếu Marketing chịu trách nhiệm thực hiện, có nút từ chối một bước và danh sách loại trừ trước mỗi đợt gửi, khiếu nại được theo dõi hằng tuần, vượt mức tháng trước thì dừng chiến dịch.
- **Chủ tịch hội đồng:** đọc quy chế. Dữ liệu đưa ra ngoài do hội đồng quyết; dùng trong công ty do owner quyết, hội đồng cho ý kiến; không chốt được hoặc cần ngân sách thì lên ban chỉ đạo.

Sau ý kiến của Steward về tỷ lệ 55% và ý kiến của DPO về mục đích mới, hội đồng chuyển từ "gửi cho toàn bộ khách đi tuyến lặp lại" sang "chỉ gửi cho khách đã đồng ý". Phạm vi còn khoảng 55% hành khách, Marketing chấp nhận.

**Bằng chứng:** Hồ sơ MKT-07 (docs/handouts/01-ho-so-caseco.md); ghi chép phiên họp trong ngay-02/lab-hoi-dong.md; trích luật trong docs/handouts/08-trich-luat-91-2025.md.
