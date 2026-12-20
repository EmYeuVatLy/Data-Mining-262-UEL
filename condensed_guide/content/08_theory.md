# Phân loại: cây, Bayes và hệ luật

## Mục tiêu và mô hình đối chứng

Phân loại học ánh xạ từ đặc trưng sang nhãn phân loại. Nhãn số nguyên không biến bài toán thành hồi quy. Phân loại nhị phân có hai lớp; đa lớp (multiclass) gán mỗi đối tượng vào một trong nhiều lớp; đa nhãn (multilabel) cho phép một đối tượng có nhiều nhãn cùng lúc. Sai số huấn luyện là khả năng khớp dữ liệu đã học, sai số trên tập kiểm tra ước lượng lỗi trên quần thể theo phép chia đã thiết kế. Không có “accuracy của thuật toán” độc lập dữ liệu, pipeline và thiết kế đánh giá.

DummyClassifier dự đoán lớp phổ biến hoặc theo xác suất tiên nghiệm giúp kiểm tra mô hình có thêm giá trị so chiến lược đơn giản. Nếu tỷ lệ lớp dương bằng 1%, accuracy 99% của mô hình luôn âm có recall=0. Chi phí FN/FP và khả năng hành động quyết định độ đo. LAB-CLASS đặt mọi mô hình trên cùng phép chia train/test của Wine; LAB-SPAM dùng dữ liệu thật và chọn mô hình theo CV trước tập kiểm tra.

## Cây quyết định và phép chia

Tại nút có tỷ lệ lớp p_c, entropy là $-\sum_c p_c\log_2p_c$, Gini=$1-\sum_c p_c^2$. Information gain là entropy trước chia trừ tổng entropy ở các nút con có trọng số số dòng. Gain ratio chia gain cho split information để giảm ưu ái thuộc tính có nhiều nhánh; cần xử lý split information=0 và các heuristic lựa chọn đi kèm của thuật toán gốc. CART tạo split nhị phân; ID3/C4.5 có thiết kế khác [@han, ch. 8].

Ví dụ nhãn (0,0,1,1), entropy=1 và Gini=0.5. Nếu split thành (0,0) và (1,1), độ hỗn tạp ở cả hai nút bằng 0 nên gain=1. Nếu split thành (0,1) và (0,1), gain=0. Tạo một nhánh riêng cho mỗi ID sẽ cho độ hỗn tạp trên tập huấn luyện bằng 0 nhưng không dự đoán tốt người mới; ID không tự là đặc trưng hợp lý chỉ vì gain cao.

Thuật toán đệ quy: chọn split tốt nhất trong đặc trưng/ngưỡng hợp lệ; chia dữ liệu; dừng khi thuần, cỡ nút quá nhỏ, độ sâu đạt giới hạn hoặc không cải thiện; gán phân phối lớp cho lá. Tiền cắt tỉa (pre-pruning) đặt giới hạn sớm; hậu cắt tỉa (post-pruning) xây cây rồi cắt theo sự đánh đổi giữa lỗi và độ phức tạp. Cost-complexity pruning của CART tối ưu lỗi cộng alpha số lá; chọn alpha bằng tập thẩm định/CV, không bằng tập kiểm tra.

Cây thường không cần StandardScaler cho phép chia theo một thuộc tính và các phép đổi đơn điệu, nhưng missing/categorical support phụ thuộc cài đặt. Permutation importance và impurity-based importance khác nhau; impurity importance có thể ưu ái biến nhiều mức. Đường rule từ root tới lá là giải thích cục bộ dễ đọc, không chứng minh quan hệ nhân quả. Nút ít mẫu có xác suất thô và dễ biến động.

## Naive Bayes và các phân phối

Bộ phân loại Bayes chọn lớp có xác suất hậu nghiệm lớn nhất; vì mẫu số giống các lớp, có thể so $\log P(c)+\sum_j\log P(x_j\mid c)$. Dùng log tránh underflow khi nhân nhiều hàm hợp lý nhỏ. GaussianNB giả định từng đặc trưng liên tục có phân phối chuẩn trong lớp; MultinomialNB dùng số đếm hoặc các trọng số không âm theo mô hình multinomial thực hành; BernoulliNB mô hình hóa hiện diện/vắng mặt; CategoricalNB cho thuộc tính rời rạc mã hóa phù hợp.

Phép làm trơn Laplace cộng alpha vào số đếm: với Bernoulli $\theta_{jc}=(N_{jc}+\alpha)/(N_c+2\alpha)$. Ví dụ lớp 0 có ba dòng và đặc trưng thứ nhất xuất hiện 0 lần, alpha=1 cho 1/5, không phải 0. Một query có bit 1 vẫn có giá trị hợp lý dương. Mẫu số multinomial lại dùng tổng số đếm token cộng alpha*V, không dùng N_c+2alpha. Không dùng GaussianNB cho TF-IDF chỉ vì muốn “Bayes”.

Naive Bayes thường có chi phí huấn luyện xấp xỉ O(nd) với biểu diễn ma trận đặc và chi phí dự đoán O(Cd) cho mỗi điểm với C lớp; khi dùng ma trận thưa, chi phí còn phụ thuộc số phần tử khác 0. Giả định độc lập có điều kiện thường không đúng hoàn toàn, nhưng phân loại vẫn có thể hữu ích vì argmax ít nhạy hơn giá trị xác suất hậu nghiệm. Cần calibration riêng nếu dùng xác suất để tính chi phí, không gọi xác suất thô là rủi ro đã được xác nhận.

## Bayesian belief networks

Đồ thị có hướng không chu trình (DAG) biểu diễn phép phân rã $P(X_1,\ldots,X_d)=\prod_j P(X_j\mid Pa_j)$. Không có cạnh không đồng nghĩa độc lập biên; cấu trúc chain, fork và collider có quy tắc độc lập có điều kiện khác nhau. Với fork C→X,C→Y, X và Y độc lập khi biết C. Với collider X→C←Y, điều kiện hóa trên C có thể tạo phụ thuộc giữa X,Y. Không đọc mọi mũi tên của một mạng học từ quan sát thành tác động nhân quả.

Suy luận chính xác có thể liệt kê mọi cấu hình biến ẩn, hoặc variable elimination tái sử dụng factor. Độ phức tạp tăng theo treewidth, không chỉ số nút. Học tham số khi biết graph khác học cấu trúc; graph nhiều cha đòi bảng CPT lớn và nhiều dữ liệu. LAB-BAYES có DAG ba biến và kiểm tra tổng joint=1 cùng xác suất hậu nghiệm khớp BernoulliNB. Đây không phải thuật toán tự tìm DAG tốt nhất.

## Rule-based và associative classification

Luật IF điều kiện THEN lớp có coverage và accuracy/confidence. Luật có thể xung đột, nên cần thứ tự ưu tiên, bỏ phiếu hoặc trọng số; không luật nào khớp thì có default. Sequential covering học một luật tốt, loại/giảm trọng số các dòng đã cover rồi lặp; cần pruning để tránh thuộc lòng. Trích rule từ cây cho cấu trúc khác với học trực tiếp rule.

Associative classification sinh mẫu có label ở vế phải rồi chọn/prune rules; CBA, CMAR, CPAR có cơ chế khác nhau về sinh, chọn và phối hợp luật. Bản giáo dục LAB-RULE sinh điều kiện 1-2 item, giữ confidence≥0.8 và coverage≥2, dự đoán bằng luật đầu khớp. Nó minh họa nguyên lý chứ không thay cài đặt đầy đủ các phương pháp lịch sử. Với dữ liệu thật, discretization và chọn rule phải nằm trong tập huấn luyện.
