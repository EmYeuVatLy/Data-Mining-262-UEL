# Bảng tra thuật toán và thuật ngữ

## Chọn phương pháp theo câu hỏi

|Câu hỏi|Khởi đầu phù hợp|Kiểm tra trước khi dùng|
|---|---|---|
|Dự đoán nhãn bảng|Dummy, logistic, cây|Nguồn nhãn, thời điểm đặc trưng, imbalance|
|Phân loại văn bản|TF-IDF + NB/linear model|Trùng văn bản, language, vocabulary rò rỉ thông tin|
|Dự đoán số|Median/mean, ridge|Horizon, đơn vị, target rò rỉ thông tin, phần dư|
|Nhóm dạng cầu|k-means|Thang đo, điểm ngoại lệ, k và khởi tạo|
|Nhóm phi lồi|DBSCAN/OPTICS|Chỉ số đánh giá, eps, mật độ, nhiễu fraction|
|Nhóm ellipsoid mềm|GMM|Hiệp phương sai, khởi tạo, BIC/tập thẩm định|
|Quan hệ giỏ hàng|Apriori/FP-growth|Grain giao dịch, support/số đếm, redundancy|
|Điểm khác thường|IQR/LOF/Isolation Forest|Nhãn thật, review, contamination assumption|
|Tổng hợp đa chiều|SQL/OLAP cube|Grain, keys, additive measures|
|Chuỗi có thứ tự|Lag/sequence mining|Timestamp, gap, horizon, future rò rỉ thông tin|

## Thuật ngữ đối chiếu

**Observation/unit of analysis:** đơn vị quan sát/phân tích, quyết định một hàng có nghĩa gì. **Đặc trưng:** đặc trưng, chỉ được dùng nếu có ở thời điểm cần. **Target/label:** đại lượng mục tiêu/nhãn, cần định nghĩa quy trình tạo. **Estimator:** đối tượng học tham số; **transformer:** đối tượng đổi biểu diễn. **Hyperparameter:** lựa chọn ngoài vòng fit, được chọn bằng tập thẩm định. **Rò rỉ thông tin:** sử dụng thông tin không được phép từ tập kiểm tra/tương lai/quy trình nhãn.

**Support:** tỷ lệ hoặc số đếm giao dịch chứa tập mục; phải nói đang dùng dạng nào. **Confidence:** xác suất có điều kiện thực nghiệm của rule, khác khoảng tin cậy. **Lift:** tỷ lệ so độc lập, không phải doanh thu tăng. **Centroid:** trung bình vector; **medoid:** quan sát đại diện thật. **Điểm lõi/điểm biên/nhiễu:** vai trò điểm theo DBSCAN. **Responsibility:** xác suất hậu nghiệm component GMM; **membership:** mức thuộc fuzzy, không tự đồng nghĩa xác suất.

**Bias:** sai lệch có hệ thống theo định nghĩa đang xét; **phương sai:** biến thiên theo lấy mẫu/ngẫu nhiên, không chỉ phương sai một cột. **Calibration:** độ phù hợp giữa xác suất dự báo và tần suất; **discrimination:** khả năng phân biệt/xếp hạng, không phải fairness. **Drift:** biến đổi phân phối/quá trình; **thông tin nguồn gốc:** thông tin nguồn và chuỗi xử lý. **Mô hình đối chứng:** mốc so sánh có ý nghĩa; **reproducibility:** khả năng thực hiện lại quy trình với điều kiện đã ghi.
