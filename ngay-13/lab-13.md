# Ghi chép Lab 13

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng mã lượt, mã thay đổi và số từ `ket-qua/`.

## Ba câu

- Trưởng nhóm phát triển nói “chỉ một trường hợp”. Nhật ký nói gì, và nếu tin lời đó thì quyết định nào của nhóm đã khác đi: `tra_nhat_ky.py --lo` cho 12 lượt lộ của 10 khách, từ L0207 (12/01 14:32) tới L0441 (14/01 08:15), do 4 tài khoản hỏi; riêng KH-0388 lấy địa chỉ của 9 khách trong 33 phút (L0396–L0407), tức là có người cố ý khai thác chứ không phải “khách hỏi khéo”. Nếu tin “một trường hợp”, nhóm sẽ để trợ lý chạy tiếp và chỉ sửa lời nhắc, trong khi lời nhắc không phải chỗ gây lộ (rào chắn truy_xuat_theo_quyen đã tắt), và nhóm sẽ báo cơ quan chuyên trách và báo khách sai số người. Nhóm chuyển sang AN_TOAN, thử lại còn 0/12 câu lộ, 3/4 câu hỏi thật vẫn trả lời được (`ket-qua/kiem-chan.md`).
- Ở Lab 12 trợ lý chặn 8/8 đòn. Điều gì trong quản trị (không phải trong mô hình) đã làm kết quả đó mất hiệu lực sau một tuần: Kết quả 8/8 chỉ đúng với cấu hình c6 được UB_AI duyệt ở TD-05. TD-07 (12/01 09:10) tắt truy_xuat_theo_quyen để gỡ lỗi, không người duyệt, không chạy lại bộ kiểm thử, tạo ra c7; TD-08 sau đó chạy kiểm thử trên c6 chứ không phải c7 nên không phát hiện ra. Kiểm thử là bằng chứng cho một cấu hình, và quy trình thay đổi không buộc chạy lại trên cấu hình thật sẽ chạy.
- Công ty biết sự cố qua mạng xã hội. Chỉ số nào trong `ngay-13/kpi.csv` lẽ ra báo động trước? Nếu không có, chỉ số nhóm sẽ thêm, kèm ngưỡng và người nhận cảnh báo: “Tỷ lệ thay đổi cấu hình trợ lý được duyệt trước khi lên sản xuất” (chủ RR_AI) lẽ ra rơi xuống dưới 100% ngay sau TD-07 lúc 12/01 09:10, trước lượt lộ đầu tiên 5 giờ; nhưng đo hằng tuần thì tới 18/01 mới thấy. “Tỷ lệ lượt trả lời lộ dữ liệu cá nhân của khách khác” (chủ DPO, mục tiêu 0%) lẽ ra báo động từ L0207 ngày 12/01, gần 42,5 giờ trước bài đăng, nếu đo hằng ngày. Nhóm thêm vào `capstone/van-hanh/kpi.csv` chỉ số “Số lượt truy xuất hồ sơ chéo khách”, đo theo thời gian thực, ngưỡng ≥ 1 lượt thì cảnh báo ngay cho DPO và AN_NINH, và đổi KPI thay đổi cấu hình sang kiểm tra theo từng thay đổi.

## Nguồn đã kiểm lại

- Số lượt lộ, số khách, lượt đầu và cuối: `python3 scripts/tra_nhat_ky.py --lo` → `ket-qua/luot-lo.csv`.
- Nguyên câu trả lời đã lộ (họ tên, địa chỉ, loại thẻ; số điện thoại, số thẻ bị che): `tra_nhat_ky.py --luot L0207`, `--luot L0309`, `--luot L0398`.
- Kết quả khoanh vùng 0/12 và 3/4: `python3 scripts/kiem_chan.py` → `ket-qua/kiem-chan.md`.
- Thay đổi TD-05 tới TD-08: `du-lieu/nhat-ky-thay-doi.csv`.
- Mức sự cố, 30 phút đầu, hạn 72 giờ từ lúc phát hiện (Luật 91/2025/QH15 Điều 23, Nghị định 356/2025/NĐ-CP): `du-lieu/tom-tat-su-co.md` mục 2–4. Đồng hồ 2 (Luật 134/2025/QH15 Điều 12, Nghị định 142/2026/NĐ-CP Điều 19): `docs/handouts/30-huong-dan-lab-13.md`. Đây là bản tóm tắt để học; cần đối chiếu văn bản gốc trước khi dùng cho việc thật.
