# Xác suất, đại số tuyến tính và tối ưu

## Xác suất có điều kiện và định lý Bayes

Với $P(B)>0$, xác suất có điều kiện là $P(A\mid B)=P(A\cap B)/P(B)$. Độc lập nghĩa là $P(A\cap B)=P(A)P(B)$; độc lập có điều kiện theo C là điều khác: $P(A,B\mid C)=P(A\mid C)P(B\mid C)$. Hai biến có thể phụ thuộc khi gộp nhưng độc lập trong từng lớp. Điều này giải thích vì sao giả định Naive Bayes liên quan đến lớp chứ không yêu cầu các cột độc lập trong toàn bảng.

Từ hai cách viết xác suất đồng thời, ta có
$$P(C\mid E)=\frac{P(E\mid C)P(C)}{\sum_{c}P(E\mid c)P(c)}.$$
Ở đây $P(C)$ là xác suất tiên nghiệm, $P(E\mid C)$ là hàm hợp lý, mẫu số là xác suất bằng chứng và kết quả là xác suất hậu nghiệm. Không được hoán đổi $P(E\mid C)$ với $P(C\mid E)$.

Ví dụ giả định có 1% trường hợp dương thật; bộ phát hiện có độ nhạy 90% và dương giả 5%. Trong 10,000 trường hợp, có 100 dương thật, phát hiện được 90; có 9,900 âm thật, gắn nhầm 495. Trong 585 cảnh báo, chỉ 90 là dương thật. Xác suất hậu nghiệm $90/585=0.153846$. Đây là phép tính xác suất, không phải lời khuyên y tế. Bài học là tỷ lệ nền ảnh hưởng mạnh đến giá trị của cảnh báo.

## Kỳ vọng, phương sai và hiệp phương sai

Kỳ vọng của biến rời rạc là $E[X]=\sum_x xP(X=x)$. Phương sai là $E[(X-E[X])^2]$, có đơn vị bình phương. Hiệp phương sai $\operatorname{Cov}(X,Y)=E[(X-E[X])(Y-E[Y])]$ đo sự đồng biến theo đơn vị gốc; tương quan chia cho độ lệch chuẩn để không còn đơn vị. Trung bình mẫu là ước lượng, không bằng kỳ vọng quần thể một cách tất định.

Cho mẫu $(1,2,3,8)$, tổng 14 và trung bình 3.5. Bình phương lệch lần lượt 6.25, 2.25, 0.25, 20.25, tổng 29. Phương sai mô tả theo mẫu số n là 7.25; phương sai mẫu với mẫu số n-1 là $29/3\approx9.6667$. Hai con số trả lời hai quy ước khác nhau. NumPy `var` mặc định ddof=0, pandas `var` mặc định ddof=1; phải ghi quy ước khi đối chiếu.

## Vector, ma trận và phép chiếu

Vector đặc trưng $x_i$ có d thành phần; $Xw$ tạo n dự đoán tuyến tính cùng lúc. Nếu thêm cột 1 vào X, phần tử đầu của w là hệ số chặn. Tích vô hướng $x^Ty$ liên quan góc và độ dài; chuẩn Euclidean $\|x\|_2=\sqrt{x^Tx}$. Ma trận $X^TX$ đối xứng nhưng có thể suy biến nếu các cột phụ thuộc. Không nên tính nghịch đảo trực tiếp chỉ vì công thức trên giấy có $(X^TX)^{-1}$; least-squares bằng QR/SVD ổn định hơn.

Ma trận hiệp phương sai của X đã center là $S=X^TX/(n-1)$. Trị riêng lớn biểu thị hướng biến thiên lớn. SVD viết $X=U\Sigma V^T$; vector cột của V là hướng chính, và $\lambda_j=\sigma_j^2/(n-1)$. Dấu của một vector riêng không thay đổi không gian chiếu. Khi hai trị riêng bằng nhau, ngay cả cơ sở trong không gian đó cũng có thể quay; kiểm tra output bằng không gian hoặc tái tạo thay vì so từng hệ số.

## Gradient descent và điều chuẩn

Với hồi quy tuyến tính, đặt
$$L(w)=\frac{1}{2n}\|Xw-y\|_2^2,\qquad \nabla L(w)=\frac{1}{n}X^T(Xw-y).$$
Lấy đạo hàm từng thành phần của bình phương sai số cho $\partial L/\partial w_j=n^{-1}\sum_i x_{ij}(x_i^Tw-y_i)$. Cập nhật $w^{(t+1)}=w^{(t)}-\eta\nabla L(w^{(t)})$. Tốc độ học quá lớn có thể làm loss tăng hoặc phân kỳ; quá nhỏ học chậm. Biến đổi thang đo của đặc trưng làm đổi điều kiện số và tốc độ hội tụ.

Ví dụ $x=(1,2,3)$, $y=(2,4,6)$ và hệ số chặn 0: tại $w=(0,0)$, gradient hệ số chặn=-4 và gradient hệ số góc=$-28/3$. Với eta=0.1, bước đầu là $(0.4,0.93333)$. Dự đoán khi đó $(1.33333,2.26667,3.2)$, loss giảm từ $28/3$ xuống khoảng 1.88148. LAB-MATH lưu vết các bước và so nghiệm với least squares.

Ridge thêm $\alpha\|w\|_2^2$ theo quy ước loss của bộ giải; Lasso dùng chuẩn L1 tạo hệ số đúng bằng 0; Elastic Net phối hợp. Tên alpha giống nhau không bảo đảm cùng thang đo giữa thư viện hoặc hàm mục tiêu. Hệ số chặn thường không bị phạt. Điều chuẩn là lựa chọn bias để giảm phương sai, không là cách chứng minh tác động nhân quả của đặc trưng.

Sai phân trung tâm $[L(w+h e_j)-L(w-h e_j)]/(2h)$ giúp kiểm tra đạo hàm. h quá nhỏ gây triệt tiêu số thực, quá lớn có sai số xấp xỉ. LAB-MATH và LAB-MLP dùng sai phân để kiểm tra cơ chế trước khi huấn luyện. Không gradient-check ngay điểm không khả vi của ReLU/L1 rồi kết luận code sai.
