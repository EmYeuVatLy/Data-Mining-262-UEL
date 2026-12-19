# Kiểm tra PDF

- Công cụ build: XeLaTeX/MiKTeX, 3 lượt thành công từ mã nguồn bàn giao. PDF có 109 trang, 23 chương tính cả đối chiếu/thực hành/đề ôn.
- Log cuối không có Overfull, Missing character, undefined citations/references, multiply-defined labels hoặc yêu cầu chạy lại.
- Render đủ 109 trang ở scale 1.25 bằng PyMuPDF; xem toàn bộ qua 7 contact sheets. Mở thêm trang độ phân giải đầy đủ để đọc công thức, bảng tính, lời giải và code.
- Các trang được xem kỹ gồm phần gradient, bảng kết quả spam/nhà ở, FP-tree, thống kê mô tả, k-means tính tay, PCA tính tay và copula/code cuối. Các phiên bản trung gian được sửa rồi render lại.
- Kiểm tra tự động không thấy span vượt vùng trang an toàn, ký tự thay thế U+FFFD hoặc trang gần trắng. Kiểm tra bằng mắt không thấy chữ/bảng/code chồng nhau hoặc bị cắt.
- Font văn bản/toán trong bản LaTeX được nhúng; hình Matplotlib có glyph Type3 nội tại nên không yêu cầu font hệ thống ở máy đọc. Dấu tiếng Việt được đối chiếu trong ảnh và chữ trích xuất.
- Bảng dài tự lặp header khi sang trang; code xuống dòng hiển thị bằng [cont]. Thân bài 11pt, code 9pt, A4 và lề 2.25cm. Không nén toàn bảng thành ảnh nhỏ.
- Trắc nghiệm: 12 câu có đáp án chọn và giải thích phương án. Tự luận/phân tích quy trình: 12 câu có mạch suy luận, công thức/bảng trung gian khi phù hợp và thang điểm riêng. Các trang này được kiểm tra sau lần viết lại cuối.

Các cảnh báo Underfull còn lại không biểu thị tràn; các vị trí tương ứng đã được rà qua ảnh. Kiểm tra trình bày không thay thế một đợt phản biện khoa học độc lập; các phạm vi chưa triển khai đầy đủ được ghi trong ma trận.
