# Quyết định 0003 · Chia sẻ dữ liệu khách đi sân bay cho đối tác bảo hiểm

- Hồ sơ: MKT-07 · Phần B
- Ngày họp: 2026-12-01
- Tầng: hội đồng
- Kết quả: Từ chối
- Quyết định: Không gửi tên, số điện thoại, ngày đón của khách đi sân bay cho đối tác bảo hiểm du lịch theo mô hình đối tác trả 15.000 đồng cho mỗi khách trong danh sách.
- A (người ký, một chức danh): Chủ tịch hội đồng dữ liệu
- R: Trưởng Data Engineering (cung cấp log xuất dữ liệu, điều kiện 4)
- C: DPO, Trưởng khối Vận hành, Steward dữ liệu chuyến đi, Trưởng Marketing, Trưởng Pháp chế
- I: Tổng giám đốc, Văn phòng governance
- Căn cứ pháp lý: Luật 91/2025/QH15 Điều 7 khoản 6 cấm "mua, bán dữ liệu cá nhân, trừ trường hợp luật có quy định khác". Tên và số điện thoại xác định được từng hành khách nên là dữ liệu cá nhân (Điều 2 khoản 1). Đối tác trả tiền cho mỗi khách có trong danh sách, tức là trả tiền để nhận dữ liệu cá nhân. Đó là bán dữ liệu cá nhân, và nhóm không tìm thấy luật nào cho phép trường hợp này. Điều 15 khoản 2 điểm b chỉ cho cung cấp dữ liệu cá nhân cho tổ chức khác khi chủ thể đồng ý, và theo Điều 9 khoản 2 điểm a, b, sự đồng ý chỉ có hiệu lực khi khách biết rõ mục đích và bên nhận dữ liệu. Trường "đồng ý nhận khuyến mãi" hiện có không nói tới việc chia sẻ cho đối tác bảo hiểm, nên không dùng làm căn cứ được. Kể cả khi xin thêm được sự đồng ý, mô hình trả tiền theo đầu khách vẫn bị Điều 7 khoản 6 cấm.
- Ngày xem lại: 15/1/2027

## Vì sao ở tầng này

Quy chế hội đồng: chia sẻ dữ liệu ra ngoài công ty do hội đồng quyết, chủ tịch hội đồng ký. Đối chiếu bốn tín hiệu leo thang:

- **Dữ liệu rời công ty: có.** Danh sách tên, số điện thoại, ngày đón được gửi cho một công ty khác. Tín hiệu này đủ để vượt quyền owner.
- **Rủi ro pháp lý: có.** Điều 7 khoản 6 (mua bán dữ liệu cá nhân) và Điều 15 khoản 2 điểm b (cung cấp cho bên khác cần đồng ý).
- **Chạm hơn một owner: không.** Dữ liệu chỉ thuộc bảng chuyến đi, owner là trưởng khối Vận hành.
- **Cần ngân sách hoặc đổi ưu tiên: không.** Đề xuất không xin ngân sách, không đổi ưu tiên của công ty. Hội đồng tự chốt được nên không cần lên ban chỉ đạo; tổng giám đốc được báo sau (I).

## Điều kiện

Điều kiện để mở lại hồ sơ:

1. Trưởng Marketing nộp hồ sơ mới không thu tiền theo đầu khách, theo một trong hai cách: (a) đối tác đưa ưu đãi, CaseCo hiển thị trong ứng dụng, khách tự bấm đăng ký và tự nhập thông tin cho đối tác, CaseCo không gửi dữ liệu; hoặc (b) CaseCo thêm một trường đồng ý riêng cho việc chia sẻ với đối tác bảo hiểm, ghi rõ tên đối tác, loại dữ liệu và mục đích theo Điều 9 khoản 2, và chỉ chia sẻ dữ liệu của khách đã bật trường này. Nộp cho văn phòng governance chậm nhất 7 ngày trước phiên hội đồng muốn xét.
2. DPO gửi ý kiến bằng văn bản kèm hồ sơ mới, xác nhận mô hình mới không thuộc Điều 7 khoản 6 và có hồ sơ đánh giá tác động theo Điều 21, trước phiên hội đồng xét hồ sơ.
3. Trưởng Pháp chế duyệt dự thảo hợp đồng với đối tác, có điều khoản cấm đối tác nhận dữ liệu cá nhân hành khách từ CaseCo và quyền kiểm toán của CaseCo, trước phiên hội đồng xét hồ sơ.
4. Đến 15/1/2027, văn phòng governance kiểm tra trong sổ quyết định: 0 lần xuất dữ liệu hành khách cho đối tác bảo hiểm; Trưởng Data Engineering cung cấp log xuất dữ liệu để đối chiếu.

## Bối cảnh

Trưởng Marketing đề xuất gửi tên, số điện thoại, ngày đón của khách đi sân bay từ 2 lần mỗi tháng cho một đối tác bảo hiểm du lịch; đối tác trả 15.000 đồng mỗi khách, Marketing muốn dùng khoản này bù chi phí khuyến mãi ở Phần A.

- **DPO:** Luật 91/2025 cấm mua bán dữ liệu cá nhân. Không thu tiền thì tránh được lỗi này, nhưng vẫn cần sự đồng ý của khách để chia sẻ cho bên khác. DPO hỏi CaseCo có trường đồng ý nào cho việc chia sẻ với bên thứ ba không; hiện chưa có, nên DPO không đề xuất chia sẻ danh sách hành khách cho đối tác bảo hiểm ở thời điểm này. Nhóm thống nhất DPO là nhân sự tư vấn về luật (C), không phải người duyệt.
- **Steward:** 7% số điện thoại sai định dạng; trường đồng ý chỉ là đồng ý nhận khuyến mãi của CaseCo, không phải đồng ý chia sẻ cho bên thứ ba.
- **Trưởng khối Vận hành (owner):** không gánh rủi ro thay Marketing; tháng trước đã có 40 khiếu nại về tin nhắn quảng cáo. Phần B vượt quyền owner vì dữ liệu rời công ty, đề nghị chờ DPO thẩm định trước khi quyết.
- **Trưởng Data Engineering:** về kỹ thuật xuất được danh sách, nhưng không quyết thay.
- **Chủ tịch hội đồng:** theo quy chế, đưa dữ liệu ra ngoài là việc của hội đồng. Hỏi còn ý kiến khác không; không có thì chốt từ chối, điều kiện mở lại theo các ý đã nêu.

Hội đồng đổi hướng khi thấy hai vấn đề chồng lên nhau: trả tiền theo đầu khách là mua bán dữ liệu cá nhân, còn bỏ tiền đi thì vẫn thiếu sự đồng ý chia sẻ cho bên thứ ba. Điều kiện không sửa được mô hình này nên kết quả là từ chối. Hai cách làm lại ghi ở điều kiện 1.

**Bằng chứng:** Hồ sơ MKT-07 (docs/handouts/01-ho-so-caseco.md); ghi chép phiên họp trong ngay-02/lab-hoi-dong.md; Điều 9, 15 trong docs/handouts/08-trich-luat-91-2025.md; Điều 7 khoản 6 đối chiếu hai bản toàn văn Luật 91/2025/QH15 (hethongphapluat.com, lsvn.vn), cùng câu chữ; chưa đối chiếu bản in Công báo.
