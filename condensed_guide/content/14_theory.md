# Phát hiện ngoại lệ

## Loại ngoại lệ và nguồn bằng chứng

Ngoại lệ toàn cục khác phần lớn toàn bộ tập; ngoại lệ theo bối cảnh chỉ khác trong bối cảnh, ví dụ doanh thu mùa thấp điểm so với cùng mùa; ngoại lệ tập thể là tập/chuỗi bất thường dù từng điểm không khác. Nhiễu là sai số hoặc biến thiên không quan tâm theo mục tiêu, nhưng không phải mọi nhiễu luôn vô nghĩa và mọi điểm ngoại lệ luôn chính xác. Cần tra nguồn trước quyết định sửa, giữ, cảnh báo hoặc điều tra [@han, ch. 12].

Supervised anomaly detection cần nhãn và có thể là bài toán phân loại với lớp dương hiếm. Unsupervised giả đa số có cấu trúc bình thường, không cần nhãn nhưng không tự có precision. Phát hiện tính mới (novelty detection) học từ tập huấn luyện chủ yếu gồm quan sát bình thường và chấm điểm mới; phát hiện ngoại lệ trong mẫu tìm những điểm khác phần còn lại. Quy tắc dùng LOF với novelty=True khác chế độ fit_predict mặc định; không sử dụng điểm đánh giá trên tập huấn luyện như hoàn toàn tương đương điểm mới.

## Phương pháp thống kê và proximity

Z-score và IQR dễ diễn giải một chiều nhưng có thể bỏ ngoại lệ nhiều chiều: điểm (5,5) có thể từng cột hợp lệ nhưng sai tương quan của dữ liệu tập trung gần đường y=-x, dù từng tọa độ vẫn nằm trong miền giá trị đã quan sát. Mahalanobis đo khoảng cách theo hiệp phương sai, nhạy ước lượng và giả định ellipsoid. Điểm bất thường dựa trên mật độ Gaussian cần kiểm tra mô hình; đuôi nặng tạo nhiều cảnh báo dù không lỗi.

kNN distance lấy khoảng cách tới láng giềng thứ k hoặc trung bình k láng giềng. LOF so mật độ tiếp cận cục bộ của điểm với láng giềng; reachability distance dùng max(k-distance của láng giềng, khoảng cách hiện tại) để ổn định. LOF>1 biểu thị mật độ địa phương thấp hơn, nhưng ngưỡng và k quyết định sensitivity. Các vùng mật độ khác nhau làm global distance ngưỡng không phù hợp.

## Isolation Forest và One-Class SVM

Isolation Forest chia ngẫu nhiên đặc trưng và split value; điểm dễ cô lập có path ngắn. Điểm đánh giá chuẩn hóa theo chiều dài đường đi kỳ vọng trong cây ngẫu nhiên, không đo xác suất gian lận. Subsample giúp giảm chi phí và hiệu ứng che lấp lẫn nhau giữa các ngoại lệ (masking). `contamination` chọn ngưỡng theo giả định; đặt 5% rồi thấy xấp xỉ 5% flagged không là phát hiện một tỷ lệ bất thường thật.

One-Class SVM tìm miền bao phủ dữ liệu theo kernel, nu liên quan giới hạn tỷ lệ lỗi trên tập huấn luyện và support vectors theo điều kiện tối ưu, không đồng nhất chính xác với mọi tỷ lệ điểm ngoại lệ dự đoán. Thang đo/gamma quyết định hình dạng miền. Khi số chiều lớn, phép chiếu ngẫu nhiên hoặc phát hiện ngoại lệ trong không gian con có thể hữu ích, nhưng tạo thêm cơ hội chọn mẫu tình cờ; cần giải thích được đặc trưng nào tạo bất thường.

## Đánh giá khi thiếu nhãn

LAB-OUTLIER báo số điểm flagged và Jaccard giao/hợp các tập cảnh báo. Đồng ý giữa phương pháp không chứng minh đúng vì chúng có thể cùng thiên lệch. Không có nhãn đối chiếu đáng tin cậy thì không báo accuracy/F1. Có thể review một mẫu theo quy trình, đánh giá known injected anomalies có nhãn rõ là synthetic, kiểm tra ổn định ngưỡng và chi phí review. Các điểm bị gắn nhãn không được tự động xóa hoặc quy kết hành vi.

Tệp Nov2Temp có hai cột high/low nhưng thiếu timestamp và metadata đơn vị, nên không dựng câu chuyện dự báo nhiệt độ theo mùa hoặc tự gọi °C. Bản dữ liệu cố định 120 dòng chỉ dùng học cách chấm bất thường. Đối với dữ liệu bán lẻ, một đơn lớn có thể khách doanh nghiệp hợp lệ; kết luận cần chứng từ và bối cảnh nghiệp vụ.
