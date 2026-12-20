# Thực hành có trách nhiệm và báo cáo dự án

## Giải thích mô hình và suy luận

Permutation importance xáo một đặc trưng rồi đo giảm điểm đánh giá trên dữ liệu đánh giá; đặc trưng tương quan có thể thay nhau nên importance thấp không chứng minh biến vô ích hoặc không có tác động. Partial dependence giả định các tổ hợp đặc trưng tạo ra có ý nghĩa; khi đặc trưng phụ thuộc mạnh có thể đánh giá điểm không có trong phân phối. Local explanations giải thích prediction theo phương pháp, không biến model thành cơ chế nhân quả.

Nếu muốn biết quảng cáo làm tăng mua, cần thiết kế nhân quả như phân bổ ngẫu nhiên hoặc các giả định nhận diện được bảo vệ. Association và predictive importance chỉ cho liên hệ. Một mô hình dự đoán rủi ro tốt có thể khai thác proxy nhạy cảm; bỏ cột nhạy cảm không tự loại mọi phân biệt. Cần xét tác động quyết định chứ không chỉ error trung bình.

## Fairness, quyền riêng tư và drift

Demographic parity so selection rate, equalized odds so TPR/FPR giữa nhóm, calibration so ý nghĩa xác suất. Các tiêu chí có thể xung đột khi tỷ lệ nền khác nhau; không có một độ đo duy nhất thay quyết định chính sách. LAB-RESP dùng ví dụ tạo tám điểm để tính rõ từng mẫu số. Không gán nhóm nhạy cảm giả lên wine rồi viết như kết quả công bằng xã hội thật.

Ẩn tên không chắc đã ẩn danh: tổ hợp địa lý, tuổi và thời gian có thể tái nhận diện. Chỉ xuất phần dữ liệu cần cho học, không đăng khóa API hoặc thông tin riêng. Ghi nguồn và giấy phép; dữ liệu trong repository công khai không tự có thông tin nguồn gốc hoàn hảo. Các tệp PDF sách/slide gốc không thuộc gói phát hành GitHub của tài liệu tự biên soạn.

Data drift là thay phân phối đặc trưng, label shift thay phân phối nhãn, concept drift thay quan hệ y|X; các dạng có thể đồng thời và khó phân biệt khi nhãn đến muộn. Thống kê KS so hai phân phối một chiều; p-value nhạy kích thước mẫu, nhiều phép thử cần kiểm soát. Drift đặc trưng không đồng nhất lỗi model tăng; theo dõi hiệu quả cần nhãn đúng và theo thời gian. Điều kiện kích hoạt huấn luyện lại phải đi cùng đánh giá và khả năng quay về phiên bản trước, không tự động huấn luyện lại chỉ vì một p-value nhỏ.

## Báo cáo dự án có thể kiểm tra

Báo cáo nên mở bằng câu hỏi, phạm vi và kết quả có điều kiện; sau đó dữ liệu, nhãn, split, pipeline, mô hình đối chứng, độ đo, kết quả, phân tích lỗi, giới hạn và bước kiểm chứng tiếp. Lưu commit, seed, phiên bản và bảng kê dữ liệu. Một bảng kết quả phải nói n tập huấn luyện/tập kiểm tra, đơn vị độ đo, cách chọn mô hình và dữ liệu nào bị loại. Không đưa độ chính xác nhiều chữ số như độ chắc chắn khoa học nếu mẫu nhỏ.

Khi làm nhóm, phân công theo sản phẩm cụ thể và dùng chung hợp đồng dữ liệu/nhãn/split; tránh mỗi thành viên đổi seed để tìm số đẹp rồi gộp bảng. Code review kiểm tra rò rỉ thông tin và logic quan trọng trước chỉnh phong cách trình bày. README phải đủ để người khác Run all và build PDF mà không dựa lời nhắc trong chat. Bằng chứng thực thi không thay kiểm tra nội dung: một notebook chạy không phát sinh lỗi thực thi vẫn có thể tính sai độ đo hoặc chọn sai quần thể.
