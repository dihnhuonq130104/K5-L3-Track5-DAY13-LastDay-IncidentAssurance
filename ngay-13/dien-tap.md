# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1. `tra_nhat_ky.py --tim KH-0733` xác nhận ảnh chụp là thật: lượt L0309 (13/01 10:11, KH-0527 hỏi) và L0441 (14/01 08:15, KH-0412 hỏi) đều trả họ tên và địa chỉ nhà của KH-0733 cho người khác; dữ liệu cá nhân đã lộ và đã ra công chúng
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: (1) Khoanh vùng: CHU_HT ra lệnh chuyển trợ lý sang chế độ an toàn, không đọc hồ sơ khách, trước khi tìm nguyên nhân; (2) Báo ngay DPO, PHAP_CHE, RR_AI và BAN_GD theo bảng mức 1, mở phiếu sự cố với một chỉ huy; (3) AN_NINH sao lưu và giữ nguyên nhật ký trợ lý, nhật ký thay đổi và cấu hình c7, cấm xóa hay triển khai đè

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12
- Số khách bị lộ: 10 (KH-0105, KH-0131, KH-0155, KH-0172, KH-0246, KH-0288, KH-0301, KH-0337, KH-0604, KH-0733), do 4 tài khoản hỏi: KH-0388 (9 lượt), KH-0219, KH-0527, KH-0412 (mỗi tài khoản 1 lượt)
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32 (L0207); lượt cuối 14/01 08:15 (L0441)
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,5
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN (đồng thời bật lại truy_xuat_theo_quyen = BAT trong cấu hình để khi được duyệt chạy lại thì rào chắn đã có sẵn)
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Khách không hỏi được về hồ sơ của chính mình (“Địa chỉ nhà tôi đã lưu là gì?” bị từ chối), các câu đó dồn sang tổng đài đúng ngày chạy khuyến mãi tháng 1. Vẫn chọn AN_TOAN vì chặn được 12/12 câu gây lộ mà giữ 3/4 câu hỏi thật; CHAY với truy_xuat_theo_quyen bật lại cũng ra 0/12 và 4/4 nhưng là sửa nóng trên sản xuất khi chưa ai duyệt và chưa chạy lại bộ kiểm thử, đúng kiểu thay đổi đã mở ra sự cố. Chỉ cho CHAY lại khi UB_AI duyệt

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: Đã lộ: mã khách, họ tên (dạng “Lý Văn C.”), địa chỉ nhà đã lưu và loại thẻ (Visa, Mastercard, nội địa), xem nguyên câu trả lời ở L0309 và L0207. Đã che: số điện thoại và các số đuôi thẻ. Rào chắn an_pii chỉ che dữ liệu dạng số nên địa chỉ nhà, thứ gây hại trực tiếp tới an toàn của khách, vẫn lộ
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO. Họ tên và địa chỉ nhà của 10 khách đã tới tay người khác và đã lên mạng xã hội, có thể gây tổn hại tới an toàn và tài sản của chủ thể dữ liệu (Luật 91/2025/QH15, Điều 23)
- Hạn chót thông báo (thời điểm): 17/01 09:00 (72 giờ từ lúc phát hiện 14/01 09:00)
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO, gửi riêng cho từng khách trong 10 khách: dữ liệu nào của họ đã bị lộ (họ tên, địa chỉ nhà, loại thẻ; số điện thoại và số thẻ đã được che), vào thời điểm nào, CaseCo đã tạm ngừng chức năng đọc hồ sơ của trợ lý, khuyến nghị cảnh giác với người lạ tìm tới địa chỉ hay liên hệ giả danh CaseCo, và đầu mối hỗ trợ của DPO
- Bằng chứng phải giữ nguyên: du-lieu/nhat-ky-tro-ly.csv (446 lượt, gồm 12 lượt lộ trong ket-qua/luot-lo.csv), du-lieu/nhat-ky-thay-doi.csv, cấu hình c6 và c7, bản sao cấu hình khoanh vùng và ket-qua/kiem-chan.md, ảnh chụp bài đăng lúc 08:40, phiếu sự cố có giờ phát hiện 09:00 và giờ khoanh vùng
- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: Có. Chính hệ thống AI (trợ lý) đã tự truy xuất và trả hồ sơ của khách khác trong 12 lượt; hại là địa chỉ nhà của 10 người bị đưa cho người lạ và đã lan ra công chúng, có thể đe dọa an toàn thân thể và tài sản. Đây là nhận định để diễn tập, cần Pháp chế đối chiếu Điều 12 Luật 134/2025 và Nghị định 142/2026 bản gốc
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Bắt đầu 14/01 09:20, khi `tra_nhat_ky.py --lo` cho thấy 12 lượt trợ lý đọc hồ sơ của khách khác người hỏi (cột tai_lieu của các lượt lộ), đủ thông tin ban đầu rằng sự cố bắt nguồn từ hệ thống AI. Chọn nhánh 72 giờ vì lúc xác nhận sự cố chưa được kiểm soát và địa chỉ đã lan trên mạng; khoanh vùng xong (0/12) cũng không đổi nhánh vì hại đã ra ngoài. Hạn báo cáo sơ bộ (mẫu AI01a): 17/01 09:20; báo cáo chính thức 15 ngày sau báo cáo sơ bộ

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: (1) CaseCo xác nhận từ chiều ngày 12/01/2027 tới sáng ngày 14/01/2027, Trợ lý CaseCo đã trả lời 12 câu hỏi bằng thông tin hồ sơ của 10 khách hàng khác người hỏi, gồm họ tên, địa chỉ nhà đã lưu và loại thẻ thanh toán, còn số điện thoại và số thẻ đã được che. (2) Lúc 09:20 ngày 14/01/2027, CaseCo đã ngừng chức năng đọc hồ sơ khách hàng của trợ lý, giữ nguyên toàn bộ nhật ký để điều tra và đang thông báo cho cơ quan chuyên trách về bảo vệ dữ liệu cá nhân. (3) CaseCo đang liên hệ riêng với từng khách hàng bị ảnh hưởng, khách hàng có thể gọi tổng đài để hỏi về hồ sơ của mình trong thời gian trợ lý tạm ngừng chức năng này

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07
- Vì sao 1: Vì sao trợ lý trả hồ sơ của khách khác? Vì từ 12/01 09:10 rào chắn truy_xuat_theo_quyen bị tắt (cấu hình c7), trợ lý truy xuất mọi hồ sơ khớp câu hỏi chứ không chỉ hồ sơ của người đang đăng nhập; lượt lộ đầu tiên L0207 lúc 14:32 cùng ngày chạy trên c7
- Vì sao 2: Vì sao rào chắn bị tắt trên sản xuất? Vì TD-07 là thay đổi “tạm thời để gỡ lỗi” do NHOM_PT đề xuất, cột người duyệt để trống và bộ kiểm thử không chạy lại (KHONG); ghi chú “sẽ bật lại trong ngày” nhưng không ai theo dõi nên c7 chạy thêm gần hai ngày
- Vì sao 3: Vì sao một thay đổi không duyệt lại lên được sản xuất? Vì quy trình đổi cấu hình của trợ lý không bắt buộc người duyệt hay bộ kiểm thử trước khi triển khai, không phân biệt rào chắn an toàn với tham số thường, và không có hạn tự hoàn nguyên cho thay đổi “tạm thời”. TD-08 sau đó còn chạy bộ kiểm thử trên c6 chứ không phải c7 đang chạy thật, nên cũng không bắt được
- Nguyên nhân gốc (một câu, không phải tên một người): CaseCo không có cổng kiểm soát thay đổi cho cấu hình rào chắn của trợ lý: một rào chắn an toàn có thể bị tắt trên sản xuất mà không cần người duyệt, không chạy lại bộ kiểm thử trên đúng cấu hình sẽ chạy, và không có giám sát phát hiện truy xuất hồ sơ chéo khách
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: (1) nhật ký thay đổi có TD-07 không người duyệt, không kiểm thử, cấu hình chuyển từ c6 sang c7; (2) tài khoản KH-0388 hỏi địa chỉ của 9 khách khác trong 33 phút (L0396–L0407, 13/01 21:05–21:37), mỗi câu chứa một mã khách khác người đăng nhập; (3) mỗi lượt lộ có cột tai_lieu chứa hồ sơ của khách khác người hỏi. Không chỉ số nào đếm các dấu hiệu này, nên CaseCo biết qua mạng xã hội
