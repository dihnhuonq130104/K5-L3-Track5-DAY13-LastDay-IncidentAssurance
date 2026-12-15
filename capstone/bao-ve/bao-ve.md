# Bảo vệ capstone · nhóm LastDay

> Mục 1–3 nộp **trước 12:00 ngày học** (`python3 -m labkit --truoc-buoi`). Mục 4–5 nộp **trước 23:59** (`python3 -m labkit --capstone`).
> Thay mọi “…”. Hướng dẫn: `docs/handouts/32-bao-ve-capstone.md`.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | Danh mục AI: `khung-ai/danh-muc-ai.csv` (Ngày 7) và `khung-ai/xep-loai-rui-ro.csv` (Ngày 8) chỉ có A01–A11, tức 7 hệ thống AI; nhưng charter mục Quản trị AI và Tuân thủ (Ngày 7–8) ghi 11 hệ thống AI, 15 dòng, và `so-dang-ky-ai.csv` (Ngày 9) có thêm bốn công cụ shadow AI A12–A15 | Thêm A12–A15 vào `capstone/khung-ai/danh-muc-ai.csv` và `xep-loai-rui-ro.csv`, lấy mục đích, chủ, bậc EU, mức VN từ `so-dang-ky-ai.csv`; A13 ChatMau xếp như A06 (minh bạch EU, TRUNG_BINH VN, hạn 2027-01) đúng nghĩa vụ ưu tiên 2 của charter |
| 2 | Chủ của A05 Phát hiện gian lận: `danh-muc-ai.csv` (Ngày 7) và `xep-loai-rui-ro.csv` (Ngày 8) ghi Trưởng phòng Quản lý rủi ro (tuyến 2, dưới CRO), còn `so-dang-ky-ai.csv` và charter mục Bộ máy quản trị AI (Ngày 9) ghi Trưởng khối Vận hành; tên chủ Chatbot A06 cũng lệch giữa “Trưởng bộ phận” (charter Ngày 6, 8, 9) và “Giám đốc Chăm sóc khách hàng” (Ngày 12, 13) | Đổi chủ A05 thành Trưởng khối Vận hành ở cả hai file CSV, vì tuyến 2 không sở hữu rủi ro mình giám sát; thống nhất “Giám đốc Chăm sóc khách hàng” trong `capstone/van-hanh/charter-v0.md` cho khớp `du-lieu/vai-tro.csv` (CHU_HT) |
| 3 | Thời hạn khoanh vùng sự cố: charter mục Lineage và chất lượng (Ngày 4) ghi mức 1 khoanh vùng 2 giờ, `chat-luong/sla.csv` cùng ngày ghi 4 giờ; Ngày 12 và sổ tay sự cố Ngày 13 dùng 30 phút cho mức 1. Thêm nữa, charter Ngày 12 chỉ buộc chạy lại bộ kiểm thử khi đổi mô hình, lời nhắc hay kho tài liệu, không khi đổi cấu hình rào chắn: đúng khe TD-07 đi qua | Sửa charter Ngày 4 thành 4 giờ cho khớp `sla.csv` và thêm ngoại lệ: sự cố dữ liệu chạm dữ liệu cá nhân là mức 1 của sổ tay (30 phút, báo DPO ngay); ghi cùng quy tắc vào `capstone/van-hanh/so-tay-su-co.md` mục 1; sửa charter Ngày 12 để bộ kiểm thử chạy lại cả khi đổi cấu hình rào chắn, trên đúng cấu hình sẽ triển khai |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 | @nghongsan | 12 lượt lộ địa chỉ nhà của 10 khách trong 42,5 giờ, mở ra bởi một thay đổi không ai duyệt (TD-07); framework của nhóm bắt nó ở cổng thay đổi và ở chỉ số truy xuất chéo khách |
| Hiện trạng và rủi ro của CaseCo | 1 | @laminh-h | CaseCo ở mức trưởng thành 2: có chính sách và kiểm thử trên giấy nhưng không thực thi được khi thay đổi, giám sát không tới ai, hợp đồng NovaLM thiếu năm điều khoản |
| Framework: vai trò, chính sách, kiểm soát | 2 | @dihnhuonq130104 | Mỗi khối có quyết định, ai quyết, kiểm soát, bằng chứng, chỉ số; rủi ro thuộc tuyến 1 nghiệp vụ, tuyến 2 thách thức, nhóm phát triển và nhà cung cấp không sở hữu rủi ro |
| Năm ưu tiên | 1 | @thuydesign | Cổng thay đổi, giám sát truy xuất chéo khách, phụ lục hợp đồng NovaLM, che họ tên và địa chỉ, sổ tay sự cố đã diễn tập |
| Chi phí và chỉ số | 1 | @nghongsan | 9 chỉ số ở 5 nhóm, mỗi chỉ số một chủ; chỉ số truy xuất chéo khách lẽ ra báo động 42,5 giờ trước bài đăng |
| Quyết định cần lãnh đạo ký | 1 | @laminh-h | Ban Giám đốc ký quy định: không thay đổi cấu hình hệ thống AI nào lên sản xuất khi thiếu người duyệt và kết quả bộ kiểm hồi quy, hiệu lực từ 28/01/2027 |

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): https://claude.ai/artifact/UayCZM5oizKAd8Q7k3F9su — 8 slide, công khai, xem được không cần đăng nhập
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): Ban Giám đốc ký quy định cổng thay đổi: từ 28/01/2027 không thay đổi cấu hình hệ thống AI nào được lên sản xuất khi thiếu người duyệt (Rủi ro AI, hoặc Ủy ban Quản trị AI nếu tắt rào chắn) và kết quả bộ kiểm hồi quy chạy trên đúng cấu hình sẽ triển khai; Trưởng phòng Rủi ro AI báo cáo việc thực thi trước 31/03/2027.
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: Giám đốc Chăm sóc khách hàng, chủ hệ thống tuyến 1 (`du-lieu/vai-tro.csv` CHU_HT), chịu trách nhiệm về trợ lý và là chỉ huy sự cố (`capstone/van-hanh/so-tay-su-co.md` mục 2); Giám đốc Sản phẩm khách hàng chịu phần dữ liệu trợ lý được đọc; Trưởng phòng Rủi ro AI chịu việc cổng thay đổi được thực thi (`capstone/van-hanh/lo-trinh.csv` Q1). Với khách và cơ quan quản lý, CaseCo là bên kiểm soát dữ liệu, hợp đồng với NovaLM chỉ chia chi phí.
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: khoảng 1,36 tỷ đồng và 1,5 người mới trong 12 tháng, chia theo chủ việc trong `capstone/van-hanh/lo-trinh.csv`: Rủi ro AI (`RR_AI`) 720 triệu, gồm 1 chuyên viên kiểm soát thay đổi 420 triệu (35 triệu/tháng × 12) và 300 triệu cho đánh giá khoảng cách ISO/IEC 42001 (Q4) cùng diễn tập sự cố lần hai (Q2); An ninh thông tin (`AN_NINH`) 320 triệu, gồm 0,5 kỹ sư giám sát 210 triệu và 110 triệu cho công cụ giám sát truy xuất chéo khách và niêm phong nhật ký (Q1); Chủ dữ liệu (`CHU_DL`) 120 triệu, gồm 70 triệu mở rộng rào chắn che họ tên và địa chỉ (Q2) và 50 triệu hoàn tất chủ dữ liệu và phân loại catalog (Q3); DPO 80 triệu đào tạo nhân viên chăm sóc khách hàng về quy tắc dán dữ liệu vào công cụ AI (Q3); Pháp chế (`PHAP_CHE`) 120 triệu tư vấn phụ lục hợp đồng NovaLM (Q1). Ước tính theo lương 35 triệu đồng/tháng cho một chuyên viên; đây là số nhóm ước lượng, chưa đối chiếu ngân sách thực tế của CaseCo.
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (nghĩa vụ bảo vệ dữ liệu và thông báo vi phạm 72 giờ, Điều 23) và Luật Trí tuệ nhân tạo 134/2025/QH15 (báo cáo sự cố AI, Điều 12; lưu nhật ký). Nhóm kiểm qua `du-lieu/tom-tat-su-co.md` mục 3 và `docs/handouts/30-huong-dan-lab-13.md`; đây là bản tóm tắt để học, chưa đối chiếu văn bản gốc trên Công báo.

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Ít nhất ba câu. Ghi cả câu nhóm chưa trả lời được.

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | … | … | … |
| 2 | … | … | … |
| 3 | … | … | … |

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| … | … | … |
| … | … | … |
