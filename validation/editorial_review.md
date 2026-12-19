# Biên tập tiếng Việt và hình thức lời giải

Áp dụng nguyên tắc của Humanizer, phiên bản 5.0.0 đọc từ https://github.com/blader/humanizer/blob/main/SKILL.md, kết hợp yêu cầu văn phong học thuật tiếng Việt của người học. Đây là biên tập để rõ nghĩa, không nhằm che nguồn gốc nội dung hay vượt công cụ nhận diện.

- Rà thuật ngữ và cấu trúc diễn đạt trong 111 đề mục của các bản thảo ban đầu; bổ sung sổ tay API, rồi viết lại riêng phần đề và lời giải theo yêu cầu cuối.
- Giải nghĩa train/validation/test, feature, variance/covariance, threshold, baseline và leakage bằng tiếng Việt. Giữ tên hàm/tham số để tra thư viện; không dịch các API thành tên không tồn tại.
- Chỉnh thủ công các vị trí dịch theo từ có thể làm sai ngữ cảnh, như metric khoảng cách, scale dùng như động từ, chất lượng dữ liệu và likelihood. Không dựa hoàn toàn vào phép thay từ tự động.
- Code, công thức, đường dẫn, trích dẫn và lời trích nguyên văn được bảo vệ khi sửa văn xuôi. Các sửa số học là một bước kiểm tra riêng; 18 phép tính được ghi ở math_audit.json.
- Trắc nghiệm được viết theo chọn đáp án và loại phương án; tự luận trình bày liên tục từ giả thiết tới kết luận, không thay bài làm bằng gạch đầu dòng hoặc đáp số. Thang điểm đặt cuối từng lời giải.
- Các mô hình/ví dụ có tên tiếng Anh được giữ hoặc chú giải, không tạo cam kết nhân quả, độ chính xác hay phạm vi vượt kết quả thực nghiệm.
