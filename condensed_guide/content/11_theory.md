# Đánh giá, chọn mô hình và giới hạn thống kê

## Thiết kế cách chia tập trước khi chọn chỉ số

IID holdout giả định tập kiểm tra đại diện các điểm mới độc lập cùng phân phối. Stratification giữ tỷ lệ lớp gần nhau, không giải quyết trùng văn bản, khách lặp hoặc phụ thuộc thời gian. Chia theo nhóm tách thực thể; chia theo thời gian tách tương lai. Một bài có thể cần cả hai, ví dụ dự báo tương lai trên khách mới: phải thiết kế riêng thay vì chọn ngẫu nhiên một splitter tiện có.

Kiểm định chéo (cross-validation, CV) chia dữ liệu huấn luyện thành các phần. Mỗi vòng học toàn bộ pipeline trên các phần dành cho huấn luyện và chấm điểm trên phần còn lại. Điểm CV được dùng để chọn siêu tham số. Trong nested CV, vòng trong thực hiện việc lựa chọn này, còn vòng ngoài đánh giá cả quy trình lựa chọn. Báo riêng điểm tốt nhất của vòng tìm kiếm thường cho đánh giá lạc quan. Sau khi thiết kế xong, fit quy trình trên toàn tập huấn luyện và chỉ một lần đánh giá tập kiểm tra cuối. Nếu đã dùng tập kiểm tra để sửa nhiều lần, cần công bố hoặc lập holdout mới.

## Confusion matrix và độ đo phân loại

Đặt lớp quan tâm là positive. TP dự đoán dương đúng; FP dương nhầm; FN bỏ sót; TN âm đúng. Precision=TP/(TP+FP), recall=TP/(TP+FN), specificity=TN/(TN+FP), F1=2PR/(P+R). Nếu mẫu số 0, thư viện cần quy tắc và người đọc cần biết lớp nào không được dự đoán. Accuracy=(TP+TN)/n, balanced accuracy là trung bình recall các lớp. Macro bình quân mỗi lớp ngang nhau, weighted theo số mẫu, micro gộp các đếm; không dùng lẫn tên.

Ví dụ TP=8,FP=2,FN=4,TN=86. Accuracy=94%, precision=0.8, recall=2/3, F1=8/11≈0.7273. Accuracy cao che một phần ba dương thật bị bỏ sót. Khi tỷ lệ lớp dương thay đổi, precision có thể đổi ngay cả giữ TPR/FPR. ROC vẽ TPR theo FPR khi đổi ngưỡng; PR vẽ precision theo recall và thể hiện tỷ lệ nền rõ hơn trong bài hiếm.

ROC-AUC đo khả năng xếp hạng dương trên âm với cách xử lý tie, không trực tiếp cho chất lượng tại ngưỡng triển khai. Average precision (AP) của scikit-learn tổng hợp precision theo các bước tăng recall; nó không nhất thiết bằng diện tích PR tính theo quy tắc hình thang. Multiclass AUC cần chỉ định one-vs-rest/one-vs-one và averaging. Điểm mô hình chỉ cần giữ thứ tự để không đổi AUC, nhưng calibration cần độ lớn xác suất đúng nghĩa.

## Ngưỡng, calibration và chi phí

Nếu xác suất hậu nghiệm được hiệu chuẩn và chỉ xét chi phí FP=C_FP, FN=C_FN, dự đoán dương khi $p>C_{FP}/(C_{FP}+C_{FN})$ trong mô hình đơn giản không có chi phí khác. Với chi phí FN=5,FP=1, ngưỡng lý thuyết 1/6. Nếu điểm đánh giá chưa được hiệu chuẩn hoặc còn năng lực xử lý cảnh báo/chi phí theo nhóm, phải tối ưu trên tập thẩm định theo mục tiêu cụ thể. Ngưỡng 0.5 không có địa vị tối ưu phổ quát.

Calibration hỏi trong những điểm dự đoán p≈0.7, có khoảng 70% dương không. Brier score là trung bình $(p-y)^2$; log loss phạt tự tin sai mạnh. Reliability curve phụ thuộc bin và cỡ mẫu. Sigmoid/isotonic calibration cần tập hoặc phần chia không dùng để fit cùng base predictions. Isotonic linh hoạt nhưng dễ quá khớp khi ít dữ liệu. Bài LAB-EVAL minh họa sigmoid calibration và chọn ngưỡng trên phần tập thẩm định bên trong tập huấn luyện spam.

## Biến thiên, bootstrap và multiple comparisons

Một seed không đo toàn bộ bất định. Các điểm CV phụ thuộc vì các phần huấn luyện chồng lấp, nên độ lệch chuẩn giữa các vòng không tự trở thành sai số chuẩn của những ước lượng độc lập. Bootstrap cần lấy theo đơn vị độc lập: nếu khách có nhiều dòng, bootstrap dòng phá cấu trúc. Với chuỗi thời gian cần block/bootstrap có giả định thích hợp. Không báo khoảng tin cậy bằng công thức IID khi dữ liệu phụ thuộc mà không giải thích.

So nhiều mô hình, nhiều đặc trưng hoặc hàng triệu luật làm tăng khả năng kết quả tốt tình cờ. Holdout độc lập, nested CV, chỉnh kiểm định nhiều giả thuyết và replication giúp kiểm soát ở các mục tiêu khác nhau. Không chọn một độ đo tốt sau khi xem mọi độ đo rồi gọi là độ đo định trước. Đường cong học biểu diễn lỗi train và validation theo lượng dữ liệu huấn luyện; nếu cả hai kém có thể bias cao, nếu tập huấn luyện rất tốt và tập thẩm định kém có thể do phương sai cao hoặc thay đổi phân phối, cần kiểm tra thay vì quy kết duy nhất.
