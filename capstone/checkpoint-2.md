# Checkpoint 2 · Khung quản trị AI v1 · Nhóm NhuCoNhuKhong

> Phiếu tự kiểm trước khi nộp Checkpoint 2 (25% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng (trong fork này, hoặc ghi rõ fork Ngày nào)
> và một câu nhóm tự đánh giá. Không còn ô “…” trước khi chạy `python3 -m labkit --checkpoint-2`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Danh mục AI (Ngày 7) | capstone/khung-ai/danh-muc-ai.csv | Dùng bản tham khảo của lớp: mọi hệ thống AI có owner là chức danh nghiệp vụ; bốn công cụ shadow AI A12–A15 mới có trong sổ đăng ký, chưa thêm vào danh mục này. |
| Xếp loại rủi ro theo hai luật (Ngày 8) | capstone/khung-ai/xep-loai-rui-ro.csv | Có căn cứ cho cả EU AI Act và Luật 134/2025; DriverFast là CAO ở EU (Phụ lục III điểm 4(a)) nhưng THAP ở Việt Nam, đã ghi chỗ hai luật lệch nhau. |
| Sổ đăng ký AI và chính sách AI (Ngày 9) | capstone/khung-ai/so-dang-ky-ai.csv, capstone/khung-ai/chinh-sach-ai.md | Chép từ fork Ngày 9 (https://github.com/dihnhuonq130104/K5-L3-Track5-DAY09-VuonSaoBang-AIOperatingModel/blob/main); cấp, người phê duyệt, hạn thẩm định lại khớp quy tắc, ba sử dụng bị cấm có cách kiểm; A10 cập nhật kiểm định gần nhất 2026-12 sau Lab 10. |
| DPIA (Ngày 6) | fork Ngày 6: https://github.com/laminh-h/K5-L3-Track5-DAY06-Aladdinva36tencuop-PrivacyLaw/blob/main/capstone/dpia-nhap.md | DPIA tệp đối tượng quảng cáo đã kết luận chấp nhận có điều kiện; DPIA của DriverFast chưa có riêng, đây là việc còn thiếu. |
| Đánh giá tác động AI (Ngày 9) | capstone/khung-ai/danh-gia-tac-dong.md | Đánh giá tác động làm cho SafeScore (A08) với 5 tác hại, mỗi tác hại có biện pháp và người chịu, nối với DPIA FaceCheck và SafeScore Ngày 6. |
| Kiểm định công bằng (Ngày 10) | ngay-10/kiem-dinh.md | Chọn DI ngưỡng 0.80 trước khi giảm thiểu; v2 bỏ năm biến, đạt DI ở cả giới (0.91), tuổi (0.95), khu vực (0.99), đã ghi các chỉ số xấu đi. |
| Model card (Ngày 10) | capstone/khung-ai/model-card.md | Đủ mười mục, số liệu khớp ket-qua/v2, có bản cho ứng viên bằng lời thường và nêu cách xin xem xét lại. |

## Soát chéo DriverFast (A10)

Cùng một hệ thống phải mang cùng thông tin ở mọi nơi. Ghi giá trị nhóm dùng ở từng file; cột cuối là `CO` hoặc `KHONG`.

| Thông tin | danh-muc-ai.csv | xep-loai-rui-ro.csv | so-dang-ky-ai.csv | danh-gia-tac-dong.md | model-card.md | Khớp? |
|---|---|---|---|---|---|---|
| Chủ hệ thống | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Không nêu A10 (file đánh giá A08 SafeScore) | Trưởng phòng Tuyển dụng tài xế | CO |
| Mức rủi ro (bậc EU, mức Việt Nam, cấp nội bộ) | Mức tác động CAO | CAO, THAP | CAO, THAP, CAP_3 | Không nêu A10 | CAP_3, CAO ở EU, THAP ở Việt Nam (mục 1, 8) | CO |
| Tác hại hay chỉ số công bằng chính | Ứng viên tài xế bị ảnh hưởng, nhân viên quyết định cuối | Nghĩa vụ EU-RM, EU-DG, EU-HO, EU-CA, EU-AR | Quy tắc R3a, R3b, R2a | Chưa có đánh giá tác động cho A10 | DI ngưỡng 0.80; tác hại chính là bị loại oan | KHONG |

## Điểm yếu nhất nhóm tự thấy

DriverFast (A10) là hệ thống nhóm kiểm định kỹ nhất nhưng chưa có đánh giá tác động và DPIA riêng: đánh giá tác động Ngày 9 làm cho SafeScore, DPIA Ngày 6 làm cho tệp đối tượng quảng cáo, nên dòng tác hại trong bảng soát chéo chưa khớp. Thêm nữa, v2 đạt DI nhưng nhãn vẫn là quyết định cũ của nhân viên, EO theo giới còn 0.12 và ô Nữ × NOI_THANH có impact ratio 0.72; nhóm chưa có nhãn lái thử thật để biết v2 có loại oan người giỏi hay không. Việc trước Checkpoint 3: làm đánh giá tác động và DPIA cho A10, thu nhãn lái thử 3 tháng, bắt buộc khai năm kinh nghiệm.
