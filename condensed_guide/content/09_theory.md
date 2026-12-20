# Phân loại nâng cao và ensemble

## k-nearest neighbors

kNN lưu tập huấn luyện và dự đoán theo k láng giềng gần nhất, thường đa số hoặc trọng số nghịch khoảng cách. k nhỏ ít bias nhưng phương sai cao; k lớn làm mượt và có thể bỏ nhóm hiếm. Thang đo của đặc trưng, cách đo khoảng cách, quy tắc xử lý hòa, dữ liệu thiếu và số chiều đều ảnh hưởng đến kết quả. Fit nhẹ không có nghĩa toàn bộ phương pháp rẻ: dự đoán vét cạn cho m điểm cần đánh giá là O(mnd), chưa kể chọn láng giềng; cấu trúc chỉ mục dạng cây có thể hiệu quả ở chiều thấp nhưng suy giảm ở chiều cao.

Ví dụ query x=3 trên tập huấn luyện một chiều: (1,A),(2,A),(4,B),(9,B). k=1 gặp tie giữa 2 và 4 nên quy tắc tie phải rõ; k=3 chọn 2,4,1 nên đa số A. Nếu đặc trưng thứ hai là thu nhập hàng trăm nghìn chưa được chuẩn hóa thang đo, thứ tự gần có thể đổi hoàn toàn. Không coi k lẻ là đủ loại mọi tie khi có nhiều hơn hai lớp hoặc khoảng cách bằng nhau.

## Logistic regression và SGD

Binary logistic dùng $p=\sigma(w^Tx+b)$ và cross-entropy nhị phân. Với một mẫu, gradient theo logit là p-y; trung bình qua n mẫu rồi thêm điều chuẩn. Softmax mở rộng sang nhiều lớp và cross-entropy categorical. Tên regression phản ánh mô hình log-odds, đầu ra nghiệp vụ vẫn là phân loại. Hệ số log-odds phụ thuộc thang đo, biến kiểm soát và điều chuẩn; không tự là odds ratio nhân quả.

SGD cập nhật theo một mẫu hoặc lô nhỏ (minibatch) thay cho gradient trên toàn bộ tập học; tốc độ học, thứ tự mẫu, stopping và lấy trung bình các bước cập nhật ảnh hưởng nghiệm. `SGDClassifier(loss='log_loss')` học mô hình tuyến tính với loss logistic nhưng không bảo đảm cùng kết quả `LogisticRegression` dùng solver khác và quy ước điều chuẩn khác. Trong stream, `partial_fit` yêu cầu cung cấp classes phù hợp; scaler cũng phải cập nhật theo luồng mà không nhìn tương lai.

## Support vector machines

Soft-margin SVM tối ưu $\frac12\|w\|^2+C\sum_i\max(0,1-y_i(w^Tx_i+b))$ với y∈{-1,1}. Margin hình học là khoảng cách tới hyperplane, không là xác suất. C lớn phạt vi phạm mạnh, có thể tăng khớp tập huấn luyện; C nhỏ điều chuẩn mạnh hơn. Kernel $K(x,z)$ tính tích vô hướng trong không gian đặc trưng mà không dựng mapping tường minh, với điều kiện kernel phù hợp.

RBF kernel $\exp(-\gamma\|x-z\|^2)$, gamma lớn ảnh hưởng từng điểm hẹp, dễ tạo biên gấp; gamma nhỏ mượt. Thang đo thay đổi khoảng cách nên làm thay ý nghĩa gamma. Kernel SVM có thể cần bộ nhớ cỡ n²; không nói độ phức tạp chung O(nd) như linear SGD. `SVC(probability=True)` cần hiệu chuẩn bổ sung và chi phí; decision_function không tự có ngưỡng xác suất 0.5.

LAB-CLASS so RBF-SVM với logistic/kNN trên wine, giữ nguyên phép chia dữ liệu và thực hiện chuẩn hóa bên trong từng phần huấn luyện của CV. Kết quả CV cao trên 178 mẫu wine không chứng minh ưu thế trên spam hoặc giá nhà. Hyperparameter selection phải đánh giá cả pipeline; nếu thử nhiều grid, nested CV giúp ước lượng quy trình lựa chọn thay vì báo điểm tốt nhất trong cùng CV như không thiên lệch.

## Mạng nơ-ron và lan truyền ngược

Một hidden layer: $Z_1=XW_1+b_1$, $H=\tanh Z_1$, $Z_2=HW_2+b_2$, $P=\sigma Z_2$. Với BCE trung bình, $\Delta_2=(P-Y)/n$. Sau đó $\nabla W_2=H^T\Delta_2$, $\nabla b_2=\sum_i\Delta_{2i}$; $\Delta_1=(\Delta_2W_2^T)\odot(1-H^2)$, $\nabla W_1=X^T\Delta_1$. Đây là chain rule đi ngược đồ thị tính toán, không là một cách tùy ý “truyền lỗi”.

LAB-MLP dùng mạng 2–3–1 học XOR. Mô hình tuyến tính không tách được XOR trong không gian gốc; lớp ẩn phi tuyến tạo biểu diễn mới. Có 6 trọng số W1, 3 bias lớp ẩn, 3 trọng số W2 và 1 bias đầu ra, tổng 13 tham số. Sai phân được dùng để kiểm tra gradient theo từng tham số trước khi huấn luyện; loss được lưu qua các bước cập nhật. Kết quả đúng cả bốn điểm học chứng minh cơ chế hoạt động trên ví dụ này, chưa đo khả năng tổng quát hóa.

ReLU giảm một số vấn đề saturation nhưng có dead units; sigmoid/tanh bão hòa cho gradient nhỏ; khởi tạo và chuẩn hóa giúp tối ưu. Batch size, learning rate, số lớp, độ rộng lớp và điều chuẩn tương tác. Early stopping cần tập thẩm định riêng, không dùng tập kiểm tra. MLP của scikit-learn trong LAB-CLASS dùng solver lbfgs trên mẫu nhỏ, khác vòng lặp gradient descent tự cài; hai ví dụ bổ sung chứ không giả cùng optimizer.

## Bagging, random forest và boosting

Bagging huấn luyện các mô hình cơ sở trên những mẫu lấy lại có hoàn lại (bootstrap), rồi lấy trung bình hoặc bỏ phiếu, giảm phương sai khi mô hình cơ sở có biến động và tương quan không quá cao. Random forest thêm lựa chọn đặc trưng ngẫu nhiên ở split để giảm tương quan cây. Out-of-bag dùng các dòng không nằm trong bootstrap của từng cây để ước lượng nội bộ; cần xét cấu trúc nhóm hoặc thời gian trước khi dùng như đánh giá triển khai. RF không tự khắc phục rò rỉ thông tin.

AdaBoost tăng trọng số các quan sát khó theo lỗi learner; phiên bản nhị phân cổ điển dùng $\alpha_t=\frac12\log[(1-\epsilon_t)/\epsilon_t]$ và $w_i\leftarrow w_i\exp(-\alpha_ty_ih_t(x_i))$. Công thức này không phải nguyên xi mọi implementation multiclass hiện đại. Gradient boosting học learner mới để xấp xỉ âm gradient loss hiện tại; với squared error, đó là phần dư. Learning rate nhỏ thường cần nhiều cây, nhưng không có bảo đảm cứ nhỏ là tốt hơn.

Voting tổng hợp dự đoán của các mô hình định trước; stacking học meta-learner trên out-of-fold predictions. Nếu meta-learner dùng prediction trên chính tập huấn luyện của base learner đã fit, nó thấy tín hiệu quá lạc quan. Imbalance có thể xử lý class_weight, ngưỡng, undersampling/oversampling; mọi resampling phải nằm trong tập huấn luyện của từng phần chia. SMOTE trên không gian one-hot cần thận trọng vì có thể tạo tổ hợp không có ý nghĩa.

## Semi-supervised, active và transfer learning

Self-training gán nhãn giả cho điểm chưa nhãn có confidence cao rồi học lại; lỗi tự tin có thể tự củng cố. Label propagation dựa vào đồ thị tương đồng và giả định nhãn biến đổi mượt trên đồ thị. Active learning chọn mẫu cần người gán nhãn, ví dụ uncertainty hoặc diversity, nhưng cần đánh giá trên holdout độc lập với việc chọn mẫu trong vòng học chủ động. Transfer learning tái sử dụng biểu diễn hoặc tham số giữa các miền, phải kiểm tra khác phân phối và nhãn.

Các nội dung này thuộc nhóm phương pháp nâng cao [@han, ch. 9], không có nguồn nhãn và miền nguồn phù hợp trong bản dữ liệu cố định để chứng minh ứng dụng kinh doanh. Ví dụ nhỏ bổ sung trong notebook chỉ kiểm tra cơ chế. Không gọi một thay đổi tập huấn luyện/tập kiểm tra ngẫu nhiên trên cùng wine là đã kiểm chứng chuyển miền hoặc active learning tiết kiệm chi phí thật.
