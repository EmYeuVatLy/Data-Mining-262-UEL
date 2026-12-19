# Kiểm tra hai bản tóm tắt

- Sổ tay tra cứu thi: 14 trang A4, 19 mục chính; tổng kết thuật toán: 14 trang A4, 7 nhóm với 46 mục chuyên đề. Một chuyên đề có thể chứa nhiều thuật toán liên quan.
- Đã biên dịch mỗi bản ba lượt bằng XeLaTeX từ main.tex tự chứa. Log cuối không có Overfull, thiếu ký tự, tham chiếu chưa xác định hoặc yêu cầu chạy lại.
- Đã render đủ 28 trang ở scale 1.5, xem toàn bộ qua hai contact sheets. Mở ảnh lớn các trang có copula, khoảng cách, pipeline Python, EM/GMM, backprop và phân cụm để kiểm tra công thức, dấu tiếng Việt, bảng và dòng code.
- Không thấy chữ/công thức/bảng vượt vùng trang an toàn, trang gần trắng do lỗi hoặc U+FFFD. Tên hàm và tham số giữ nguyên để tra thư viện; thuật ngữ quan trọng có giải nghĩa Việt-Anh.
- Đối chiếu 35 nhóm chủ đề trong coverage_matrix.csv của tài liệu đầy đủ. Phần copula/entropy/KL, kho dữ liệu/AOI, luật kết hợp, hồi quy và dữ liệu phức tạp đều có vị trí trong cả hai bản. Xem coverage_short_guides.csv.
- Các ví dụ số về Bayes, thống kê, gradient, PCA, luật kết hợp, k-means và metric nhất quán với math_audit.json của gói đầy đủ. Không đưa ra kết quả thực nghiệm mới hoặc khẳng định mọi biến thể lịch sử đã có triển khai.
- Đoạn pipeline Python trong sổ tay được chạy thử với dữ liệu số thiếu và mức phân loại mới ở test: fit/predict thành công, shape đầu ra đúng. Xem snippet_check.json. Đây là kiểm tra chức năng đoạn code, không là đánh giá hiệu năng.
- Trắc nghiệm có mẫu chọn/loại phương án; tự luận có mẫu trình tự giả thiết, công thức, bước tính, điều kiện dừng và kết luận. Các lời giải dài vẫn nằm trong bản109trang.

Bản tóm tắt ưu tiên đủ phạm vi và tra cứu; các chứng minh, output, code tự cài và nghiên cứu tình huống chi tiết cần đọc cùng bản đầy đủ và notebook.
