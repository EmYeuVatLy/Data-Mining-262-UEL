# Cách tra cứu và bản đồ môn học

**Mục đích.** Bản tra cứu cô đọng từ đề cương BMA4002/EMA4002, hai bộ slide Chương 1 và bộ slide Chương 2-5, đối chiếu Han, Kamber và Pei, *Data Mining: Concepts and Techniques*, ấn bản thứ ba Giữ cả các phần có trong đề cương nhưng không thành một chương riêng của slide, nhất là luật kết hợp và hồi quy. Các tình huống nhỏ là ví dụ học tập, không phải số liệu thực nghiệm mới. Bản đầy đủ và notebook nằm trong cùng gói; dùng mã LAB để tra sâu.

**Ký hiệu.** n: số quan sát; d: số đặc trưng; X: ma trận n hàng d cột; y: mục tiêu; C: số lớp; k: số cụm hoặc láng giềng theo ngữ cảnh. Train: tập huấn luyện; validation: tập thẩm định để chọn cấu hình; test: tập kiểm tra cuối. Mỗi công thức phải dùng đúng đơn vị quan sát và mẫu số.

|Nguồn môn học|Phần tra cứu tương ứng|
|---|---|
|Giới thiệu, KDD, loại dữ liệu, chức năng, hệ thống|Mục 2|
|Phân tích cơ bản, thống kê, hình vẽ, tương đồng; copula, entropy/KL|Mục 3-4|
|Làm sạch, tích hợp, giảm chiều, biến đổi|Mục 5-6|
|Kho dữ liệu, OLAP, đặc trưng hóa và so sánh|Mục 7|
|Tập mục thường xuyên, luật và tương quan|Mục 8|
|Cây, Bayes, luật, mạng Bayes, MLP, SVM, kNN, ensemble|Mục 9-11|
|Đánh giá, lựa chọn; hồi quy và dự báo|Mục 12-13|
|Phân cụm, mật độ, lưới, mô hình, nhiều chiều, ràng buộc|Mục 14-15|
|Ngoại lệ, chuỗi, đồ thị, web, văn bản, đa phương tiện, ứng dụng|Mục 16-17|
|Công cụ Python và cách trình bày bài làm|Mục 18-19|

**Từ khóa cần phân biệt.** Phân loại dự đoán nhãn đã định nghĩa; hồi quy dự đoán số; phân cụm khám phá nhóm theo biểu diễn và tiêu chí; luật kết hợp tìm cùng xuất hiện; ngoại lệ tìm điểm khác thường. Mô tả không tự là dự báo; dự báo không tự chứng minh nhân quả. Tên cột dạng số không quyết định thang đo của biến.


**Thuật ngữ đọc nhanh:** feature = đặc trưng; label/target = nhãn/mục tiêu; score = điểm đánh giá; metric = độ đo theo ngữ cảnh; scale = thang đo hoặc thao tác biến đổi thang đo; fit = học tham số; tuning = lựa chọn siêu tham số; baseline = mô hình đối chứng; leakage = rò rỉ thông tin; noise = nhiễu; cardinality = số giá trị phân biệt; sparse = thưa, nhiều phần tử bằng 0. Tên API giữ nguyên để tra thư viện.

**Khi gặp đề bài:** xác định tác vụ và một dòng biểu diễn gì → ghi giả thiết, ký hiệu → chọn công thức/thuật toán → tính theo bước, kiểm tra điều kiện → kết luận đúng phạm vi. Với yêu cầu đọc code, kiểm tra shape, index, thời điểm dữ liệu và vị trí fit trước khi nhìn score.

# KDD, loại dữ liệu và câu hỏi kinh doanh

**KDD**: làm sạch → tích hợp → lựa chọn → biến đổi → khai phá → đánh giá mẫu → trình bày tri thức. Có thể lặp lại bước trước khi phát hiện vấn đề. Khai phá là một bước của KDD theo nghĩa hẹp; thực hành có thể dùng tên data mining cho toàn quy trình. **CRISP-DM**: hiểu kinh doanh → hiểu dữ liệu → chuẩn bị → mô hình hóa → đánh giá → triển khai. Cần xác định quần thể, thời điểm dự báo, horizon, nguồn nhãn, metric và chi phí sai.

|Tác vụ|Đầu ra|Ví dụ đúng bản chất|
|---|---|---|
|Truy vấn, báo cáo, OLAP|Kết quả theo phép tổng hợp định trước|Tổng doanh thu theo vùng/tháng|
|Đặc trưng hóa; phân biệt lớp|Mô tả nhóm; so nhóm|Cơ cấu khách Consumer so Corporate|
|Luật kết hợp|Tập mục, luật A → B|Mặt hàng mua cùng trong một giỏ|
|Phân loại|Nhãn hoặc score lớp|Tin mới spam/ham|
|Hồi quy|Giá trị số|Giá một giao dịch nhà|
|Phân cụm|Nhóm, tâm, membership|Nhóm hành vi khách theo tần suất/giá trị|
|Ngoại lệ|Score, cảnh báo|Giao dịch cần rà soát|

**Các nguồn/biểu diễn:** bảng quan hệ có khóa và phép nối; giao dịch là tập item; warehouse tích hợp lịch sử theo chiều; cross-section là lát cắt nhiều thực thể; time series có thứ tự thời gian; panel có thực thể lặp theo thời gian; stream có thể không lưu hết; text thưa và nhiều chiều; graph có cạnh là thông tin; dữ liệu không gian có vị trí; ảnh/âm thanh có cấu trúc riêng. Cần feature extraction trước khi khai phá dữ liệu thô phức tạp.

**Phân loại hệ khai phá** theo loại dữ liệu, loại tri thức, kỹ thuật, miền ứng dụng và mức tương tác. Các nền tảng gồm cơ sở dữ liệu/kho dữ liệu, thống kê, học máy, nhận dạng mẫu, tối ưu và trực quan. Thách thức: chất lượng/khác biệt nguồn; nhiều chiều; quy mô n và số pattern; tương tác tri thức miền; quyền riêng tư; khả năng giải thích; drift; kiểm định nhiều giả thuyết.

**Ứng dụng và giới hạn:** bán lẻ dùng giỏ hàng và phân nhóm; tín dụng dùng phân loại rủi ro; viễn thông dự báo rời bỏ; vận hành dùng dự báo nhu cầu và ngoại lệ; khoa học dùng mẫu/chùm. Anomaly không đồng nghĩa gian lận. Luật mua chung không chứng minh khuyến mãi tăng doanh thu. Mô hình dùng thông tin hoàn tiền để dự báo hủy có thể rò rỉ sau sự kiện.

**Ví dụ grain:** tổng Sales chia số dòng là doanh thu trung bình dòng hàng; tổng Sales chia số Order ID khác nhau mới là giá trị trung bình đơn, với dữ liệu đơn đầy đủ. Trước join cần biết khóa và quan hệ một-một/nhiều-một/nhiều-nhiều. Một Customer ID có nhiều phiên bản không được nối tùy tiện vào mỗi fact.

# Thang đo, thống kê, trực quan và khoảng cách

**Thang đo:** nominal chỉ có giống/khác; binary là hai trạng thái, có thể đối xứng/bất đối xứng; ordinal có thứ tự, khoảng cách chưa chắc bằng nhau; interval có chênh lệch có nghĩa nhưng zero quy ước; ratio có zero thực và tỷ số có nghĩa. Postal Code dù là int vẫn thường là mã, không tính trung bình như vị trí.

$$\bar x=\frac1n\sum_i x_i,\qquad \bar x_w=\frac{\sum_i w_ix_i}{\sum_iw_i},\qquad
s^2=\frac{\sum_i(x_i-\bar x)^2}{n-1}.$$
Trung vị: giá trị giữa khi n lẻ, trung bình hai giá trị giữa khi n chẵn; mode: giá trị thường gặp nhất; IQR=Q3-Q1. Phương sai có đơn vị bình phương, độ lệch chuẩn giữ đơn vị x. NumPy var mặc định ddof=0, pandas var mặc định ddof=1. Quantile có quy tắc nội suy, cần thống nhất khi mẫu nhỏ.

**Ví dụ:** (1,2,3,8) có mean 3.5, median 2.5, tổng bình phương lệch 29; variance theo n-1=29/3≈9.6667, theo n=7.25. Mean nhạy cực trị, median bền hơn nhưng không biểu thị tổng hoặc toàn bộ đuôi phân phối.

|Biểu đồ|Dùng để xem|Cần tránh|
|---|---|---|
|Histogram/density|Hình dạng phân phối|Nhầm số chiều lớn mật độ với xác suất tại điểm|
|Boxplot|Median, quartiles, điểm ngoài râu|Coi mọi điểm ngoài râu là sai|
|Scatter, scatter matrix|Liên hệ, cụm, phi tuyến|Bỏ chồng điểm và scale|
|Q-Q/quantile plot|Đối chiếu phân phối/phân vị|Coi hình gần thẳng là mọi giả định đều đúng|
|Line plot|Diễn biến có thứ tự|Dùng thứ tự dòng như thời gian chưa xác minh|
|Heatmap/parallel coordinates|Cấu trúc nhiều biến|Không ghi cách scale hoặc aggregate|

$$r_{XY}=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum_i(x_i-\bar x)^2\sum_i(y_i-\bar y)^2}}.$$
Pearson đo tuyến tính, không cần chuẩn chỉ để tính r; kiểm định có giả định riêng. r=0 không loại phi tuyến. Spearman là Pearson của hạng; công thức $1-6\sum d_i^2/[n(n^2-1)]$ dùng trực tiếp khi không có ties. Tương quan không xác nhận nhân quả.

$$d_p(x,y)=\left(\sum_j|x_j-y_j|^p\right)^{1/p},\ p\ge1;\quad
\cos(x,y)=\frac{x^Ty}{\|x\|\|y\|};\quad J(A,B)=\frac{|A\cap B|}{|A\cup B|}.$$
p=1 Manhattan, p=2 Euclidean, p→∞ Chebyshev; Mahalanobis xét covariance nhưng cần ước lượng nghịch đảo ổn định. Cosine không định nghĩa cho vector 0 nếu chưa có quy ước. Jaccard bỏ đồng vắng mặt, simple matching giữ 0-0. Gower gộp khoảng cách số chia range và khác biệt categorical, loại phần thiếu khỏi mẫu số trọng số. Ví dụ tuổi khác 20/range 40 và vùng khác: Gower=(0.5+1)/2=0.75. Thang đo và số chiều lớn ảnh hưởng khoảng cách.

# Entropy, KL, copula và phụ thuộc

$$I(x)=-\log_2p(x),\qquad H(P)=-\sum_i p_i\log_2p_i,\qquad H(P)\le\log_2m.$$
I là lượng tin của một kết quả; H là lượng tin kỳ vọng của phân phối. Entropy đạt tối đa khi m kết quả đồng xác suất, bằng 0 khi một kết quả chắc chắn. Dùng $0\log0=0$. Sự kiện hiếm có I cao không có nghĩa phân phối gần tất định có H cao. Entropy thị phần biểu thị phân tán, chưa chứng minh cạnh tranh hoàn hảo.

$$H(P,Q)=-\sum_i p_i\log q_i,\qquad
D_{KL}(P\|Q)=\sum_i p_i\log\frac{p_i}{q_i}=H(P,Q)-H(P).$$
KL không âm, bằng 0 khi hai phân phối bằng nhau (trên miền thích hợp); không đối xứng, không là metric. Nếu p_i>0, q_i=0 thì vô hạn. Base 2 cho bit, log tự nhiên cho nat. P=(0.5,0.5), Q=(0.9,0.1): H(P)=1 bit, H(P, Q)≈1.737, KL≈0.737. Histogram, bin và smoothing ảnh hưởng ước lượng thực nghiệm.

**Nghịch lý Simpson:** tỷ lệ A tốt hơn B trong từng nhóm nhưng kém hơn khi gộp có thể do trọng số nhóm khác. Không tự chọn gộp/phân tầng để có kết luận mong muốn; cần câu hỏi và thiết kế nghiên cứu phù hợp.

**Copula (biên liên tục):** $F_{XY}(x,y)=C(F_X(x),F_Y(y))$. U=F_X(X), V=F_Y(Y) có biên Uniform(0,1); copula tách cấu trúc phụ thuộc khỏi phân phối biên. Với biên rời rạc, copula không duy nhất theo cùng nghĩa. Khi đủ trơn:
$$f_{XY}(x,y)=f_X(x)f_Y(y)c(F_X(x),F_Y(y)).$$

|Họ|CDF và điều kiện đang dùng|Phụ thuộc đuôi tiệm cận|
|---|---|---|
|Gaussian|$C_\rho(u,v)=\Phi_\rho(\Phi^{-1}u,\Phi^{-1}v)$, $|\rho|<1$|Cả hai bằng 0; vẫn có phụ thuộc ở ngưỡng hữu hạn|
|Clayton|$(u^{-\theta}+v^{-\theta}-1)^{-1/\theta}$, $\theta>0$|Dưới $2^{-1/\theta}$; trên 0|
|Gumbel|$\exp\{-[( -\ln u)^\theta+(-\ln v)^\theta]^{1/\theta}\}$, $\theta\ge1$|Trên $2-2^{1/\theta}$; dưới 0|

Gumbel theta=1 là độc lập uv; Clayton theta → 0+ tiến về độc lập. Theta=2: Clayton lambda dưới≈0.7071, Gumbel lambda trên≈0.5858. Chọn họ theo dạng phụ thuộc, nhất là đuôi; không coi correlation bằng nhau là cùng toàn bộ cấu trúc phụ thuộc. Biến đổi biên đơn điệu tăng giữ copula nhưng có thể đổi Pearson.

# Làm sạch, tích hợp và biến đổi dữ liệu

**Chất lượng:** độ đúng, đầy đủ, nhất quán, kịp thời, tin cậy và diễn giải được theo mục tiêu. Missing MCAR/MAR/MNAR là giả định về cơ chế, không suy chỉ từ tỷ lệ thiếu. Thiếu dưới 5% không tự cho phép xóa không thiên lệch; thiếu nhiều không tự khiến biến vô ích.

|Vấn đề|Cách xử lý có điều kiện|Điểm kiểm tra|
|---|---|---|
|Thiếu|Xóa có căn cứ; mean/median/mode; KNN/iterative; indicator|Fit imputer từ train; không coi số điền là dữ liệu đo thật|
|Nhiễu/cực trị|Tra nguồn; binning/smoothing; robust transform; winsorize nếu hợp lý|Không xóa chỉ để đạt kiểm định chuẩn|
|Trùng|Xét grain, ID, nội dung, thời gian|Hai giỏ giống nhau có thể là hai lần mua thật|
|Tích hợp|Entity resolution, schema/đơn vị, quy tắc xung đột|Khóa, cardinality, số dòng/tổng trước-sau join|
|Lệch kiểu|Parse số/ngày, chuẩn hóa nhãn|01/02 có thể bị hiểu ngược ngày/tháng|

**Ngoại lệ một chiều:** $IQR=Q_3-Q_1$; hàng rào $[Q_1-1.5IQR,Q_3+1.5IQR]$; $z=(x-\mu)/\sigma$. IQR=0, SD=0 cần quy tắc riêng. ±3 σ có cách đọc đặc biệt dưới chuẩn, không phổ quát cho đuôi nặng. MAD=median(|x-median x|) bền hơn, nhưng cũng có thể bằng 0.

**Thang đo:** z-score dùng mean/SD train; min-max $(x-a)/(b-a)$ dùng min/max train, test có thể ra ngoài [0,1]; robust scaling dùng median/IQR. Scale không làm biến tuân chuẩn. Log 1 p phù hợp miền x>-1 về toán học, thường dùng x≥0 để nén đuôi phải; không áp tùy tiện cho profit âm. Không scale lại test độc lập.

**Encoding:** one-hot tránh thứ tự giả của nominal; ordinal chỉ dùng thứ tự có nghĩa; target encoding dùng y nên cần cross-fitting trong train. Unknown category cần quy tắc. Rời rạc hóa equal-width nhạy cực trị, equal-frequency nhạy giá trị trùng; supervised binning phải học trong train. Hierarchy có thể do chuyên gia hoặc do dữ liệu tạo, cần ghi nguồn.

**ETL/ELT:** extract-transform-load so extract-load-transform; khác thời điểm biến đổi, không tự bảo đảm sạch. Khi join theo lịch sử, dùng khóa phiên bản hoặc ID+valid_from≤date<valid_to. Không được có hiệu lực chồng lấn. Dùng merge validate many_to_one, kiểm tra không mất/nhân fact. Tương quan cao không đủ kết luận hai cột cùng nghĩa.

**Quy trình chống leakage:** định nghĩa mục tiêu/thời điểm → tách test theo row/group/time đúng bài → Pipeline gồm imputer, encoder/scaler, chọn/giảm đặc trưng, model → CV/tuning chỉ trong train → fit lại train → đánh giá test cuối. Không đưa biến sau sự kiện hoặc feature tính từ y vào đầu vào.

# Giảm dữ liệu, PCA và nền tối ưu

**Ba hướng:** giảm chiều (chọn/trích đặc trưng), giảm số lượng (sampling, histogram, aggregation, mô hình tham số), nén (lossless/lossy, wavelet). Filter chọn theo thống kê; wrapper đánh giá tập con bằng model; embedded chọn trong mục tiêu như Lasso. Chọn feature nhìn toàn y trước CV gây leakage.

**PCA:** (1) chọn biến và scale nếu cần; (2) định tâm; (3) $S=X_c^TX_c/(n-1)$; (4) tìm trị riêng giảm dần và vector riêng trực chuẩn; (5) giữ k hướng, $Z=X_cV_k$; (6) tái tạo $\hat X_c=ZV_k^T$. Tỷ lệ giữ $\sum_{j\le k}\lambda_j/\sum_j\lambda_j$. PCA giữ variance/xấp xỉ bình phương, không bảo đảm giữ nhãn hoặc ý nghĩa kinh tế.

**Ví dụ tính tay:** (1,1),(2,2),(3,3) có tâm(2,2), $S=\begin{pmatrix}1&1\\1&1\end{pmatrix}$, trị riêng 2 và 0, PC1=(1,1)/sqrt 2; Z=(-sqrt 2,0, sqrt 2), giữ 100%. Dấu PC có thể đảo; khi trị riêng bằng nhau còn có thể đổi cơ sở trong cùng không gian. So reconstruction/không gian, không so dấu mù quáng.

**SVD:** $X_c=U\Sigma V^T$, $\lambda_j=\sigma_j^2/(n-1)$. TruncatedSVD thường không center để giữ sparse, không đồng nhất PCA centered. Haar wavelet cặp(a, b) → $(a+b)/\sqrt2,(a-b)/\sqrt2$; bỏ coefficient nhỏ là nén mất thông tin. Sampling phải giữ đúng đơn vị độc lập/nhóm nếu muốn suy luận.

**Hồi quy tuyến tính và gradient:**
$$\hat y=Xw,\quad L(w)=\frac1{2n}\|Xw-y\|^2,\quad
\nabla L=\frac1n X^T(Xw-y),\quad w\leftarrow w-\eta\nabla L.$$
Cột 1 cho intercept; eta quá lớn có thể phân kỳ, scale kém làm hội tụ chậm. Dùng lstsq/QR/SVD thay vì tính inverse trực tiếp khi giải least squares. Hessian $X^TX/n$ bán xác định dương; feature phụ thuộc có thể khiến nghiệm hệ số không duy nhất.

**Điều chuẩn:** Ridge phạt L2, làm co hệ số; Lasso phạt L1 có thể tạo hệ số 0; Elastic Net phối hợp. Alpha phải chọn theo validation; C trong logistic/SVM thường là nghịch mức điều chuẩn, không thay alpha một-một giữa mọi bộ giải. Intercept thường không bị phạt. Regularization giảm variance bằng đổi bias, không làm hệ số thành tác động nhân quả.

**Ví dụ GD:** x=(1,2,3), y=(2,4,6), w=(0,0) gồm intercept/slope. Gradient=(-4,-28/3); eta 0.1 cho w mới=(0.4,14/15). Loss đầu 28/3, sau≈1.88148. Kiểm tra gradient bằng sai phân trung tâm $[L(w+he_j)-L(w-he_j)]/(2h)$, tránh h quá nhỏ/lớn.

# Kho dữ liệu, OLAP, cube và đặc trưng hóa

**Warehouse:** hướng chủ đề, tích hợp, có lịch sử và tương đối ổn định để phân tích. OLTP ưu tiên giao dịch/cập nhật/toàn vẹn; OLAP ưu tiên đọc, tổng hợp, đa chiều. Data lake lưu dữ liệu nhiều dạng; lakehouse kết hợp một số đặc tính quản trị/bảng của warehouse với lake, không là tên đồng nghĩa mọi hệ.

**Mô hình:** star có fact trung tâm và dimensions tương đối phẳng; snowflake chuẩn hóa dimension; fact constellation có nhiều facts chia sẻ dimensions. Grain phải xác định trước measures. Conformed dimensions cùng định nghĩa cho phép so các facts. Snapshot tồn kho khác fact dòng bán.

|Measure|Tổng hợp|Ví dụ|
|---|---|---|
|Additive|Cộng trên các chiều thích hợp|Sales, quantity cùng đơn vị|
|Semi-additive|Không cộng được trên một số chiều|Tồn kho không cộng dọc thời gian|
|Non-additive|Tính lại theo thành phần/đối tượng|Margin, distinct customer|
|Distributive / algebraic / holistic|Gộp aggregate / giữ số statistic cố định / cần nhiều thông tin hơn|SUM / AVG từ SUM, COUNT / median tổng quát|

**Bẫy average:** A có đơn 100,200; B có đơn 900: trung bình chung 1200/3=400, không phải(150+900)/2=525. Margin=tổng Profit/tổng Sales, không mặc định mean margin dòng.

**OLAP:** roll-up tăng mức tổng hợp; drill-down giảm mức; slice cố định một chiều; dice chọn vùng nhiều điều kiện; pivot đổi trục; drill-through về bản ghi chi tiết. ROLAP dùng bảng quan hệ/SQL; MOLAP cấu trúc đa chiều; HOLAP kết hợp. Full/partial/no materialization đổi chi phí lưu/cập nhật và độ trễ truy vấn. Bitmap index hợp một số workload/cardinality, không luôn tối ưu.

**Cube:** d chiều có $2^d$ cuboids, không phải chỉ $2^d$ ô; số ô phụ thuộc cardinality và sparsity. Iceberg chỉ giữ ô đạt ngưỡng. COUNT/sum không âm có tính thích hợp để tỉa; SUM có âm có thể phá suy luận đó. BUC phân hoạch/đệ quy và prune, phải xét cả chiều ALL; MultiWay chia chunk và chia sẻ aggregation; Star-Cubing nén cây/chia sẻ tính. Shell fragments tiền tính theo nhóm ít chiều; sampling cube cho ước lượng; discovery-driven gợi ô có residual lớn để drill; top-k hỗ trợ truy vấn xếp hạng.

**AOI (attribute-oriented induction):** chọn lớp mục tiêu/đối chiếu → bỏ thuộc tính không tổng quát hữu ích → nâng cấp theo concept hierarchy → gộp tuple và cộng trọng số → kiểm tra ngưỡng/diễn giải. Characterization mô tả lớp; discrimination so lớp ở cùng cấp khái niệm. Tỷ trọng vùng trong Segment có mẫu số là số/giá trị của Segment; không đảo thành tỷ trọng Segment trong vùng. AOI không bắt buộc full cube, nhưng generalization có thể mất khả năng drill-down nếu bỏ chi tiết.

# Tập mục thường xuyên và luật kết hợp

Với n giỏ, $s(X)=count(X)/n$. A, B rời nhau và khác rỗng cho luật A → B:
$$s(A\to B)=s(AB),\quad conf=\frac{s(AB)}{s(A)},\quad
lift=\frac{s(AB)}{s(A)s(B)},\quad leverage=s(AB)-s(A)s(B).$$
Conviction=$(1-s(B))/(1-conf)$ khi mẫu số dương; conf=1 cần xét giới hạn/suy biến. Lift>1 cho liên hệ dương theo tỷ lệ nền, =1 độc lập thực nghiệm, <1 âm; chưa là causal effect. Confidence có hướng; lift cặp cố định đối xứng. Kulczynski là mean hai conditional confidence, cosine=$s(AB)/\sqrt{s(A)s(B)}$. Thay số giỏ rỗng có thể đổi support/lift dù confidence giữ nguyên.

**Apriori:** L1 từ đếm singleton → join L(k-1) để tạo Ck → prune nếu bất kỳ tập con k-1 không phổ biến → scan đếm Ck → giữ Lk → dừng khi rỗng. Cơ sở: X⊆Y thì count(Y)≤count(X); tập không phổ biến không có superset phổ biến. Output có thể tăng mũ theo số item, không có bảo đảm luôn tuyến tính.

**Ví dụ đủ bước:** 5 giỏ ABC, AB, AC, BC, ABC, minsup 0.4 → count ≥ 2. L1: A4, B4, C4; L2: AB3, AC3, BC3; L3: ABC2; không có bậc 4. A → B: support 3/5, confidence 3/4, lift 15/16=0.9375, leverage=-0.04. Confidence 0.75 vẫn thấp hơn tỷ lệ nền B0.8.

**FP-growth:** đếm lọc item → sắp theo support toàn cục → xây prefix tree và header → lấy conditional pattern base có trọng số cho từng suffix → xây conditional tree → đệ quy. Với thứ tự A, B, C của ví dụ: node A count 4; AB count 3; ABC count 2; AC count 1; root-BC count 1. Conditional base của C: AB:2, A:1, B:1. Trọng số đường là count node C, không count tổ tiên.

**Eclat:** vertical TID sets, $T(X\cup Y)=T(X)\cap T(Y)$; đếm bằng cỡ giao, thường DFS. **Closed:** không có proper superset cùng support; giữ thông tin support qua closure. **Maximal:** không có proper superset phổ biến; nén hơn, mất support các tập con. Trong ví dụ, ABC maximal duy nhất nhưng không suy count AB=3 từ count ABC=2.

**Mở rộng:** multilevel theo taxonomy, có thể minsup khác từng mức; multidimensional kết hợp các thuộc tính/đã rời rạc; constraint-based đẩy điều kiện tỉa khi hợp lệ. Monotone: đã thỏa thì superset thỏa; anti-monotone: đã vi phạm thì superset vi phạm; succinct lọc sớm theo tập item; convertible tùy thứ tự. Average price không anti-monotone tổng quát. Pattern dài/colossal, compressed/approximate mining đánh đổi tính đầy đủ và chi phí. Chọn luật xem số đếm, redundancy, ổn định và khả năng hành động, không chỉ lift.

# Cây quyết định và hệ luật

**Cây phân loại:** chia dữ liệu theo feature/ngưỡng; mỗi lá gán lớp/phân phối lớp. Chọn split giảm impurity có trọng số. Dừng khi thuần, không cải thiện, depth/cỡ lá giới hạn; có thể post-prune. Mã ID có thể làm train thuần nhưng không có quy tắc hữu ích cho đối tượng mới.

$$H(D)=-\sum_c p_c\log_2p_c,\qquad Gini(D)=1-\sum_c p_c^2,$$
$$Gain(D,A)=H(D)-\sum_v\frac{|D_v|}{|D|}H(D_v),\qquad
GainRatio=\frac{Gain}{-\sum_v q_v\log_2q_v},\quad q_v=|D_v|/|D|.$$
Split information=0 thì ratio không xác định. Cần dùng tiêu chí/heuristic của đúng thuật toán gốc khi so gain ratio. ID3 ưu tiên information gain, C4.5 phát triển gain ratio/xử lý liên tục và missing theo thiết kế, CART chia nhị phân và cost-complexity pruning. `DecisionTreeClassifier(criterion='entropy')` không trở thành C4.5 chỉ nhờ đổi criterion.

**Ví dụ:** nhãn(0,0,1,1): H=1, Gini 0.5. Chia(0,0)|(1,1) cho H con 0, Gain 1. Chia(0,1)|(0,1) cho H con 1, Gain 0. Với p=(0.75,0.25), Gini 0.375, H≈0.811278 bit. Nêu rõ xác suất lớp và trọng số nhánh khi tính, không lấy trung bình H con không trọng số trừ khi nhánh bằng cỡ.

**Pruning:** pre-pruning giới hạn depth, min_samples_leaf; post-pruning cắt cây theo lỗi/độ phức tạp, CART dùng $R_\alpha(T)=R(T)+\alpha|leaves(T)|$ theo định nghĩa R phù hợp. Chọn alpha trong validation/CV. Cây thường không cần scale cho split một chiều, nhưng categorical/missing support phụ thuộc implementation. Impurity importance có thể ưu ái nhiều mức; không là tác động nhân quả.

**Rule-based:** IF điều kiện THEN lớp. Coverage là số/tỷ lệ được điều kiện bao phủ; rule accuracy/confidence là phần đúng trong các điểm được bao phủ. Luật có thể xung đột; cần thứ tự, bỏ phiếu hoặc trọng số, và default nếu không khớp. Trích rule từ cây khác học trực tiếp rule bằng sequential covering: tìm một rule tốt → prune → giảm/loại các điểm đã cover theo thiết kế → lặp.

**Associative classification:** sinh rule có nhãn vế phải từ frequent patterns, chọn/prune/tổng hợp rule. CBA thiên rule ordering/classifier construction; CMAR phối hợp nhiều luật theo cơ chế riêng; CPAR kết hợp tìm kiếm và trọng số theo thiết kế. Không nhận một vài luật confidence cao là triển khai đầy đủ mọi phương pháp. Rời rạc hóa và chọn rule dựa y chỉ trong train; hỗ trợ thấp dễ overfit. Rule dễ đọc vẫn có thể sai hoặc dùng proxy nhạy cảm.

# Bayes và mạng xác suất

$$P(C\mid E)=\frac{P(E\mid C)P(C)}{\sum_cP(E\mid c)P(c)}.$$
Prior=P(C), likelihood=P(E|C), posterior=P(C|E). Không đảo conditional. Ví dụ prior 1%, sensitivity 90%, FPR5%: $P(A)=.9(.01)+.05(.99)=.0585$, posterior=.009/.0585=2/13≈15.38%. Theo tần số kỳ vọng 10000:100 dương → 90TP;9900 âm → 495FP;90/585 đúng cảnh báo.

**Naive Bayes** giả định các feature độc lập có điều kiện theo lớp:
$$\hat c=\arg\max_c\left[\log P(c)+\sum_j\log P(x_j\mid c)\right].$$
Dùng log tránh underflow; độc lập có điều kiện không đòi độc lập biên. Phân loại có thể hữu ích khi giả định xấp xỉ, nhưng probability cần kiểm tra calibration.

|Biến thể|Đầu vào/giả định|Ước lượng quan trọng|
|---|---|---|
|GaussianNB|Biến số, Gaussian từng feature trong lớp|Mean/variance theo lớp; ổn định variance 0|
|BernoulliNB|Bit hiện diện/vắng mặt|$P(x_j=1|c)=(N_{jc}+\alpha)/(N_c+2\alpha)$|
|MultinomialNB|Count/feature không âm, hay dùng văn bản|$\theta_{jc}=(N_{jc}+\alpha)/(\sum_lN_{lc}+\alpha V)$|
|CategoricalNB|Feature rời rạc có các mức|Count mức theo lớp + smoothing thích hợp|

Ví dụ Bernoulli: lớp có 3 điểm, feature hiện diện 0 lần, alpha 1 → theta 1/5, không phải 0. Đối với điểm truy vấn bit 0 dùng(1-theta), không bỏ các bit vắng như một công thức count khác. Smoothing tránh zero frequency, không sửa mọi giả định phụ thuộc.

**Bayesian network:** DAG và $P(X_1,\ldots,X_d)=\prod_jP(X_j\mid Pa_j)$. Học CPT khi biết graph khác học cấu trúc. Fork C → X, C → Y: X⊥Y|C. Chain X → C → Y: có thể chặn đường khi biết C theo graph. Collider X → C←Y: điều kiện trên C có thể tạo phụ thuộc. Cạnh học từ quan sát không tự thành causal arrow.

**Suy luận:** nhân các factor/CPT, cố định evidence, cộng theo biến ẩn, chuẩn hóa posterior. Variable elimination tái sử dụng factor; complexity phụ thuộc treewidth và cardinality, không chỉ số node. Mọi CPT có tổng 1 theo trạng thái con khi giữ cha; joint có tổng 1. Với thiếu label/ẩn, EM là một cơ chế học tham số dưới giả định mô hình, có local optima.

# kNN, logistic, SVM, mạng nơ-ron và ensemble

**kNN:** chọn metric/scale → tính khoảng cách tới train → lấy k gần nhất → vote hoặc weighted vote. k nhỏ ít làm mượt nhưng variance cao; k lớn có thể mất nhóm hiếm. Tie cần quy tắc, k lẻ không xử lý mọi tie multiclass. Fit nhẹ, brute-force m điểm truy vấn khoảng O(mnd); tree search không luôn hiệu quả khi d cao. Dùng phân loại khách/nhận dạng tương đồng khi metric có ý nghĩa.

**Logistic:** $p=\sigma(w^Tx+b)$, $\sigma(z)=1/(1+e^{-z})$, BCE $=-n^{-1}\sum[y\log p+(1-y)\log(1-p)]$. Gradient theo logit=(p-y)/n. Softmax cho multiclass. Hệ số là thay đổi log-odds theo điều kiện của mô hình, không tự causal. SGD dùng từng điểm/minibatch, nhạy learning rate, thứ tự, scale; cùng loss không đồng nghĩa cùng nghiệm với solver khác.

**SVM nhị phân**, y∈{-1,1}:
$$\min_{w,b}\frac12\|w\|^2+C\sum_i\max(0,1-y_i(w^Tx_i+b)).$$
Max margin có soft penalty. C lớn phạt vi phạm mạnh, dễ fit mạnh hơn; C nhỏ điều chuẩn hơn. Kernel RBF=$\exp(-\gamma\|x-z\|^2)$; gamma lớn ảnh hưởng hẹp, nhạy scale, dễ biên gấp. Kernel phải hợp lệ, không mọi hàm similarity là kernel PSD. Decision score không là probability; kernel SVM có thể tốn bộ nhớ n². Linear model hợp text sparse lớn hơn trong nhiều bài.

**Backprop một lớp ẩn:** $H=\tanh(XW_1+b_1)$,$P=\sigma(HW_2+b_2)$. Với BCE trung bình:
$$\Delta_2=(P-Y)/n,\quad \nabla W_2=H^T\Delta_2,\quad \nabla b_2=\sum_i\Delta_{2i},$$
$$\Delta_1=(\Delta_2W_2^T)\odot(1-H^2),\quad \nabla W_1=X^T\Delta_1,\quad \nabla b_1=\sum_i\Delta_{1i}.$$
Forward → loss → backward chain rule → cập nhật → lặp/dừng. Hidden phi tuyến cho biểu diễn XOR; train đủ 4 điểm không đo generalization. ReLU/tanh/sigmoid có điều kiện gradient khác. Check shape và sai phân; không chia n hai lần. Early stopping dùng validation, không test.

|Họ tổng hợp|Cơ chế|Điểm cần nhớ|
|---|---|---|
|Bagging|Bootstrap learner rồi average/vote|Giảm variance; không sửa leakage|
|Random forest|Bagging cây + chọn feature ngẫu nhiên ở split|Giảm tương quan cây; OOB cần xét group/time|
|AdaBoost|Tăng trọng số mẫu khó, phối learner|Nhạy noise; công thức binary không là mọi bản multiclass|
|Gradient boosting|Fit learner theo âm gradient loss hiện tại|Squared loss cho residual; learning rate/số cây tương tác|
|Voting/stacking|Tổng hợp trực tiếp / meta-learner|Stacking phải dùng out-of-fold predictions|

# Đánh giá, lựa chọn và mất cân bằng

**Chọn phép chia:** random/IID cho quan sát mới cùng phân phối; stratified giữ tỷ lệ lớp, không tách khách lặp; group split tách thực thể; time split giữ tương lai. Loại trùng spam theo nội dung trước split để tránh cùng tin ở cả hai bên. Không tùy tiện xóa các giao dịch giống nhau nếu đó là sự kiện hợp lệ.

**CV đúng:** trong mỗi fold fit toàn pipeline bằng fold train; validation chỉ transform/predict. Grid search chọn bằng CV train; refit trên train; test cuối không dùng chọn. Nested CV có outer loop đánh giá cả inner search. SD các fold có overlap không tự thành SE/CI của các phép đo độc lập. Baseline bắt buộc để hiểu giá trị tăng thêm.

$$Accuracy=\frac{TP+TN}{n},\quad P=\frac{TP}{TP+FP},\quad
R=\frac{TP}{TP+FN},\quad F_1=\frac{2TP}{2TP+FP+FN}.$$
Specificity=TN/(TN+FP), FPR=FP/(FP+TN). Balanced accuracy là mean recall các lớp; macro mỗi lớp ngang nhau, weighted theo cỡ lớp, micro gộp counts. Với mẫu số 0 cần quy ước và nêu lớp chưa dự đoán. Support trong classification_report là số mẫu lớp, khác support giỏ hàng.

**Ví dụ chuẩn:** TP8, FP2, FN4, TN86 → n 100, accuracy.94, precision.8, recall 2/3, F1=8/11≈.7273. Always-negative khi positive 1% có accuracy 99%, recall 0. F1 không dùng TN nên không thể hiện mọi chi phí.

**ROC/PR:** ROC vẽ TPR theo FPR; PR vẽ precision theo recall. AUC dùng score để đo xếp hạng, không đo chất lượng mọi threshold. AP của sklearn không nhất thiết bằng diện tích hình thang PR. Precision phụ thuộc tỷ lệ nền p: $P=tp/[tp+f(1-p)]$ khi t=TPR, f=FPR giữ cố định. AUC multiclass phải chỉ rõ cách gộp.

**Threshold/cost:** nếu posterior p đã calibrated, chỉ có C_FP, C_FN và chi phí dự đoán đúng 0, chọn positive khi $p>C_{FP}/(C_{FP}+C_{FN})$. FN5, FP1 → threshold 1/6; khi score chưa phải probability, tối ưu threshold theo validation/cost/review capacity. Không sửa ngưỡng theo test.

**Calibration:** tần suất đúng phải phù hợp xác suất dự báo; Brier=mean((p-y)²), log loss phạt tự tin sai. Sigmoid/isotonic fit trên fold/tập độc lập với base fitting; reliability plot nhạy bin/cỡ mẫu. Imbalance: class_weight, threshold, resampling trong fold train; SMOTE có giả định hình học, không fit trước split. Learning curve xem train/validation score theo lượng train; drift/label sai cũng có thể tạo khoảng cách score.

# Hồi quy, dự báo và chẩn đoán

**Tuyến tính/bội:** y≈b+Σw_jx_j; tuyến tính theo tham số, có thể thêm polynomial/spline làm feature. Min SSE cho least squares. Sai số/hệ số/giả định suy luận khác đánh giá dự đoán. Normality không là điều kiện để máy tính được nghiệm OLS; CI/kiểm định cổ điển có giả định bổ sung. Ngoại sinh và thiết kế mới quyết định cách hiểu causal.

$$MAE=\frac1n\sum_i|y_i-\hat y_i|,\quad RMSE=\sqrt{\frac1n\sum_i(y_i-\hat y_i)^2},\quad
R^2=1-\frac{\sum_i(y_i-\hat y_i)^2}{\sum_i(y_i-\bar y_{test})^2}.$$
MAE/RMSE giữ đơn vị y, RMSE nhấn lỗi lớn; R² có thể âm. Baseline median train tối ưu MAE hằng, mean train tối ưu MSE hằng. MAPE khó khi y 0 và nhạy mẫu số nhỏ. Với test(150,500), baseline 200: MAE 175, RMSE≈215.058. Không dùng mean test làm mô hình triển khai chỉ vì metric R² dùng mean test trong định nghĩa.

**Ridge/Lasso/Elastic Net:** giảm variance qua penalty; scale để mức phạt có ý nghĩa so cột; Lasso có thể chọn biến. Multicollinearity làm hệ số kém ổn định dù prediction có thể hữu ích. sqft_living=sqft_above+sqft_basement gần cấu trúc cộng: không diễn giải riêng như mọi feature thay đổi độc lập. Polynomial bậc cao giảm train error nhưng dễ overfit và ngoại suy vô lý.

**Đánh giá giá nhà:** xác định id, giữ/tách các giao dịch lặp theo mục tiêu; split theo ngày không cho cùng ngày xuyên hai tập nếu cần; TimeSeriesSplit theo ngày trong train; chọn alpha bằng train CV; so baseline/model trên cùng holdout; xem residual và lỗi theo nhóm. Dùng price/sqft làm feature dự báo price là target leakage.

**Chuỗi thời gian:** xác định origin và horizon trước tạo lag. Rolling cho ngày t cần shift để không chứa y_t. One-step cập nhật actual quá khứ khác dự báo cả tháng từ hôm nay. Multi-step dùng direct theo horizon hoặc recursive với prediction bước trước, không dùng actual chưa biết. Seasonal naive chỉ dùng lịch sử sẵn có tại origin, kể cả horizon>chu kỳ.

**Chẩn đoán và bất định:** residual theo fitted/time/group giúp phát hiện thiên lệch, heteroskedasticity hoặc thiếu cấu trúc; không xác lập một nguyên nhân duy nhất. Confidence interval của mean khác prediction interval cá thể. ±1.96RMSE không tự là khoảng 95% mọi bài. Conformal split cần điều kiện exchangeability; không tự giữ bảo đảm dưới time drift. Dự báo tốt không chứng minh một chính sách làm tăng kết quả.

# Phân cụm phân hoạch và phân cấp

**k-means:** tối thiểu $J=\sum_i\|x_i-\mu_{z_i}\|^2$. Khởi tạo k tâm → gán nearest center → mean từng cụm → lặp khi nhãn/tâm/objective ổn định hoặc max_iter. Mỗi bước không tăng J, không bảo đảm global optimum. Brute-force T vòng khoảng O(Tnkd). k-means++ chọn theo xác suất tỷ lệ bình phương khoảng cách tới tâm gần nhất, không luôn chọn xa nhất; nhiều starts giảm rủi ro local optimum. Cụm rỗng cần quy tắc.

**Mẫu tính tay:** điểm(0,0),(0,2),(2,0)|(8,8),(8,10),(10,8), tâm đầu(0,0),(8,8). Nhãn sau gán giữ hai nhóm trên. Tâm mới(2/3,2/3),(26/3,26/3). Bình phương lệch mỗi cụm:8/9,20/9,20/9 → SSE mỗi cụm 16/3, tổng 32/3. Gán tiếp không đổi → dừng. Đổi tên nhãn 0/1 không làm phân hoạch khác.

**k-medoids/PAM:** medoid là điểm thật, tối ưu tổng dissimilarity (không phải luôn SSE). BUILD/khởi tạo → gán → xét swap medoid/non-medoid cải thiện → lặp đến không cải thiện. Bền hơn trước một số outlier so mean, dùng được metric phù hợp, nhưng xét swap tốn kém. CLARA lấy mẫu, tìm medoids rồi đánh giá toàn dữ liệu; CLARANS tìm kiếm ngẫu nhiên trong không gian bộ medoid. Không thay chỉ seed của k-means rồi gọi các tên này.

**Phân cấp:** agglomerative từ singleton gộp; divisive từ một nhóm tách. Dendrogram cut ở height/số cụm theo mục tiêu. Single linkage=min khoảng cách cặp → chaining; complete=max → gọn; average=mean cặp; Ward=min tăng SSE → cần Euclidean phù hợp. Full pair distances có thể O(n²) bộ nhớ; gộp sớm sai thường không được hoàn tác.

**BIRCH:** CF=(N, LS, SS) cộng được; centroid=LS/N, radius²=SS/N-||LS/N||² với SS là tổng bình phương chuẩn. Xây CF-tree có threshold, nén microclusters rồi có thể global cluster. Hợp dữ liệu lớn kiểu metric phù hợp, nhạy threshold/order, không là giữ nguyên mọi chi tiết. **CHAMELEON:** kNN graph → subclusters → gộp theo relative interconnectivity/closeness; khác linkage Euclidean thông thường.

**Đánh giá:** $s(i)=[b(i)-a(i)]/\max(a(i),b(i))$, a trung bình trong cụm, b trung bình nhỏ nhất tới cụm khác. Cần 2≤số cụm≤n-1; báo noise nếu bỏ. Silhouette cao ưu tiên compact/separated theo metric, không mọi hình dạng. DB index thấp tốt theo scatter/separation, CH cao theo between/within. ARI bất biến hoán vị nhãn và điều chỉnh ngẫu nhiên; với nhãn thật là ngoại tại, với seed khác chỉ là stability. Elbow heuristic, không đảm bảo k thật; cluster profile/actionability cần bằng chứng riêng.

# Mật độ, lưới, mô hình và ràng buộc

**DBSCAN:** $N_\epsilon(p)$ gồm cả p. Core có ít nhất min_samples; border không core nhưng nằm lân cận core; noise chưa vào cụm. Duyệt chưa thăm → nếu core mở queue → mở rộng qua core → gán border; noise tạm có thể trở thành border. Density-connected không yêu cầu mọi cặp trong cụm cách nhau≤eps. Border chạm nhiều cụm có thể phụ thuộc thứ tự gán. Scale/eps/min_samples quyết định kết quả; bản matrix O(n²), bản neighbor index không bảo đảm luôn tuyến tính. **OPTICS:** giữ ordering, core/reachability distances, rồi trích cụm theo eps/xi; hợp khảo sát nhiều mức density, vẫn nhạy biểu diễn.

**STING:** ô lưới phân cấp lưu count/thống kê, lọc từ thô đến mịn; ranh giới bám ô. **CLIQUE:** chia mỗi chiều thành intervals → dense units 1D → join/prune dense units cao chiều theo Apriori → nối ô kề trong subspace → mô tả. Projection của ô dense không ít count hơn nên tỉa được. Width/min_density ảnh hưởng mạnh; một grid 2D nối ô không phải toàn CLIQUE/STING.

**GMM:** $p(x)=\sum_k\pi_k\mathcal N(x|\mu_k,\Sigma_k)$, pi≥0, sum 1. EM:
$$r_{ik}=\frac{\pi_kN(x_i|\mu_k,\Sigma_k)}{\sum_l\pi_lN(x_i|\mu_l,\Sigma_l)},\quad
N_k=\sum_i r_{ik},\quad \pi_k=N_k/n,$$
$$\mu_k=\frac{\sum_i r_{ik}x_i}{N_k},\qquad
\Sigma_k=\frac{\sum_i r_{ik}(x_i-\mu_k)(x_i-\mu_k)^T}{N_k}.$$
E-step tính responsibility, M-step cập nhật, lặp đến hội tụ. Có local optima/covariance suy biến; cần regularize, multiple starts. AIC=2 p-2 logL, BIC=p log n-2 logL; thấp hơn ưu tiên theo mô hình, không chứng minh số phân khúc thật. **Fuzzy c-means** tối ưu Σu^m||x-c||², m>1, sum_k u_ik=1; membership không tự là posterior GMM.

**Số chiều lớn:** nhiều chiều nhiễu khiến metric kém; feature selection/PCA khác subspace clustering (nhóm trong các tập chiều khác), projected clustering (subspace theo cụm), biclustering (nhóm hàng và cột). CLIQUE dựa grid, PROCLUS dựa medoid/chiều liên quan. Không mặc định PCA2D giữ mọi cấu trúc nhóm.

**Constraints:** must-link bắc cầu thành component; cannot-link không bắc cầu. Cannot-link trong cùng must-link component → vô nghiệm. COP-KMeans gán cụm gần thỏa điều kiện nhưng có thể thất bại theo thứ tự, không tự chứng minh vô nghiệm toàn cục. Ràng buộc obstacle cần distance/graph đường đi, không chỉ Euclidean. Graph clustering xét cạnh/cut/modularity; cộng đồng không tự xác nhận nhóm xã hội thật.

# Ngoại lệ, phương pháp và giới hạn

**Global** khác toàn tập; **contextual** khác trong bối cảnh; **collective** nhóm/chuỗi bất thường dù từng điểm không cực trị. Noise không luôn đồng nghĩa mọi giá trị sai; outlier không luôn là giá trị thật. Phải tra nguồn trước xóa, sửa hoặc quy hành vi.

|Phương pháp|Cơ chế|Điều kiện/lỗi thường gặp|
|---|---|---|
|Z-score/IQR/MAD|Ngưỡng lệch thống kê|Đuôi nặng, scale 0; chỉ gắn cờ chưa xác nhận sai|
|Density tham số/Mahalanobis|Mật độ thấp hoặc xa theo covariance|Giả định phân phối, covariance kém điều kiện|
|kNN distance|Xa láng giềng thứ k/trung bình k|Scale, k, số chiều lớn; density thay đổi|
|LOF|Tỷ lệ mật độ lân cận với điểm hiện tại|Local scale; fit_predict khác novelty trên điểm mới|
|DBSCAN/cụm|Noise, xa tâm, nhóm nhỏ/thưa|Cụm nhỏ có thể hợp lệ, eps/k ảnh hưởng|
|Isolation Forest|Dễ cô lập → path ngắn hơn|Score không là xác suất gian lận; contamination chọn ngưỡng|
|One-Class SVM|Học miền hỗ trợ theo kernel|Scale, nu, gamma; nu không đồng nhất với mọi tỷ lệ điểm được dự đoán là ngoại lệ|

**LOF:** reach-dist_k(p, o)=max(k-distance(o), d(p, o)); lrd là nghịch mean reach-distance; LOF là mean lrd(o)/lrd(p) trên láng giềng. LOF>1 cho mật độ địa phương thấp hơn theo tham số, không một kết luận lỗi tuyệt đối. **Isolation score** thường dựa $2^{-E[h(x)]/c(\psi)}$ ở định nghĩa gốc; API có thể đổi chiều/offset score, phải đọc quy ước.

**Thiết lập:** supervised cần nhãn ngoại lệ; novelty học normal tham chiếu rồi chấm mới; unsupervised tìm bất thường trong mẫu có thể nhiễm. Nếu thiếu nhãn, không có accuracy/precision/recall/F1 thực nghiệm. Có thể báo top score, tỷ lệ cảnh báo, agreement/Jaccard, stability theo threshold và review có quy trình. Chỉ đồng thuận nhiều model chưa chứng minh đúng.

**Chiều cao/context:** sparse subspaces, random projection hoặc chọn feature có thể cải thiện; tìm nhiều subspaces tăng nguy cơ pattern tình cờ. Bối cảnh cần timestamp/địa điểm/nhóm đúng; tập nhiệt độ chỉ high/low không đủ suy anomaly theo mùa hoặc mặc định đơn vị°C. Không tự dùng row order làm thời gian.

**Bài mẫu:** Q1=10, Q3=20 → IQR10, hàng rào[-5,35]; x 36 được gắn cờ. Kết luận đúng: cần rà soát theo quy tắc; không kết luận dữ liệu sai. Đặt contamination=.05 rồi model cảnh báo khoảng 5% không xác nhận “phát hiện 5% gian lận”.

# Chuỗi, văn bản, web, đồ thị và thực hành có trách nhiệm

**Sequential patterns:** A rồi B có thứ tự, khác giỏ{A, B}; đếm support theo số chuỗi chứa mẫu, không số lần lặp trong một chuỗi nếu đề định nghĩa như vậy. Apriori-style sinh ứng viên theo thứ tự; PrefixSpan tăng trưởng trên database chiếu; SPADE dùng TID/position vertical. Phải nói mẫu có cho gap, trùng thời điểm/itemset hay chỉ liền nhau. Đếm k-mer sinh học khác căn chỉnh chuỗi có match/mismatch/gap.

**Stream:** một lần đọc, bộ nhớ giới hạn; cửa sổ, incremental learning, reservoir sampling/sketches. Welford: n←n+1, delta=x-mean_old, mean_new=mean_old+delta/n, M2←M2+delta(x-mean_new), sample variance=M2/(n-1). Cập nhật O(1) state cho một biến; drift có thể đòi quên dữ liệu cũ, không chỉ cộng dồn mãi.

**Text:** tokenize → count/TF-IDF → classifier/cluster; TF-IDF và vocabulary chỉ fit train. N-gram giữ thứ tự cục bộ, bag-of-words bỏ thứ tự dài. Stemming khác lemmatization; stopword có thể chứa phủ định quan trọng; xử lý tiếng Việt khác tiếng Anh. Web content/structure/usage lần lượt là nội dung/link/log hành vi. Thu thập cần nguồn, thời điểm, phạm vi truy cập; snapshot không là dữ liệu mới nhất.

**Graph/network:** node, edge, direction, weight; degree khác weighted degree; PageRank phụ thuộc cấu trúc liên kết, damping; cộng đồng theo modularity có giới hạn độ phân giải. Graph co-occurrence cạnh là số giỏ chung, không causal. Recommendation content-based dựa thuộc tính, collaborative dựa lịch sử người-item, hybrid kết hợp; cần time/user split, precision@k/recall@k/NDCG, cold-start và exposure bias, không chỉ training fit.

**Không gian/đa phương tiện/sinh học:** haversine dùng lat/long radian, eps=r/R;1 km≈1/6371 rad theo mô hình cầu. Vật cản cần đường đi. Ảnh/âm thanh cần representation; raw pixels gần không chắc cùng ngữ nghĩa. PCA tái tạo ít lỗi không đồng nghĩa phân loại tốt nhất. Gene expression có high-dimension/batch effects; motif thường gặp không tự có chức năng sinh học xác nhận.

**Giải thích và đạo đức:** permutation importance là giảm score khi xáo cột, nhạy feature tương quan và phân phối; không là tác động nhân quả. Fairness có selection rate, TPR/FPR và calibration có thể xung đột khi base rate khác. Bỏ cột nhạy cảm chưa loại proxy. Ẩn tên chưa bảo đảm ẩn danh; ghi provenance, giấy phép, phiên bản và giới hạn.

**Drift:** data drift đổi X, label shift đổi P(y), concept drift đổi P(y|X). KS/p-value chỉ một tín hiệu theo giả định, nhạy cỡ mẫu và multiple testing; drift không tự đồng nghĩa model hỏng. Muốn causal policy effect cần thiết kế nhận diện riêng. Báo cáo dự án: câu hỏi → dữ liệu/nhãn → split → pipeline/baseline → metric/kết quả → lỗi/giới hạn → tái lập.

# Python và thư viện: mẫu đọc nhanh

**NumPy:** ndarray, dtype, shape; `*` nhân từng phần tử,`@` nhân ma trận. Broadcasting từ chiều cuối: bằng nhau hoặc 1. X(n, d)-mean(d,) hợp lệ; y(n,1)-prediction(n,) thành(n, n), có thể sai dù không exception. Slice thường view, advanced indexing thường copy; dùng copy khi sửa độc lập. `np.linalg.eigh` cho covariance đối xứng; `lstsq` tránh inverse trực tiếp.

**pandas:** loc theo nhãn, iloc theo vị trí; phép toán Series căn index. `size` đếm hàng,`count` đếm giá trị không thiếu,`nunique` đếm khác nhau. `groupby.agg` gộp;`transform` trả theo hàng;`pivot` cần khóa duy nhất,`pivot_table` aggregate có thể che trùng. CSV parse ngoài ô trước khi tách danh sách bên trong. `merge(validate='many_to_one')` bảo vệ cardinality.

**Mẫu pipeline bảng (các cột num, cat đã xác định):**

```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
prep = ColumnTransformer([
  ('n', make_pipeline(SimpleImputer(strategy='median'),
                      StandardScaler()), num),
  ('c', OneHotEncoder(handle_unknown='ignore'), cat)])
model = make_pipeline(prep, LogisticRegression(max_iter=2000))
# Xtr, ytr: train; Xte: test da tach dung muc tieu.
model.fit(Xtr, ytr)
pred = model.predict(Xte)
```

**API cần nhớ:** fit học tham số; transform áp tham số; predict cho nhãn/số; decision_function cho score; predict_proba cho xác suất ước lượng, cần kiểm tra classes_. GridSearch dùng tên bước__tham_số, score negative MAE cần đổi dấu; cross_val_score không tạo model cuối đã fit ngoài CV. Silhouette chỉ khi đủ cụm; ARI cho nhãn cụm có thể hoán vị.

|Thư viện|Vai trò/API trong môn|
|---|---|
|NumPy/pandas|Mảng, linear algebra/bảng, đọc file, groupby, merge|
|SciPy|Khoảng cách, pdist/cdist, phân phối, kiểm định, linkage|
|Matplotlib/Seaborn|Figure/axes, phân phối, scatter, heatmap; hiểu aggregate|
|scikit-learn|Pipeline, preprocess, model, CV, metric, cluster, PCA|
|mlxtend|TransactionEncoder, apriori, fpgrowth, association_rules|
|openpyxl/SQLite/NetworkX|Excel/SQL local/graph|

Với mlxtend, Boolean transaction matrix; use_colnames cho itemset tên, association_rules cần support đủ các tập con. Trong notebook đã thử 0.23.4, truyền num_itemsets rõ. Không giảm minsup tùy tiện khi pattern bùng nổ. Không tắt warning để giấu thiếu hội tụ.

# Trình bày bài làm và bảng lỗi dễ nhầm

**Trắc nghiệm:** đọc điều kiện → xác định khái niệm/công thức → tính đại lượng quyết định → chọn một phương án → giải thích vì sao phương án còn lại sai trong chính điều kiện đề. Không loại bằng mẹo ngôn ngữ nếu nội dung còn mâu thuẫn. Ví dụ confidence 0.8, support(B) 0.9 → lift 8/9<1; chọn “liên hệ âm theo lift”, không “dương vì confidence cao”.

**Tự luận thuật toán:** ghi đầu vào và tham số → trình bày quy tắc từng bước → lập bảng trung gian → điều kiện dừng → kết quả → diễn giải/giới hạn. Với Apriori cần L/C và count; cây cần tỷ lệ lớp/trọng số/gain; Bayes cần prior/likelihood/normalizer; k-means cần distance → nhãn → tâm → SSE → gán tiếp; PCA cần mean → center → covariance → eigen → project; backprop cần forward/loss/gradient/update cùng shape.

**Tự luận thiết kế:** đặt unit/quần thể/thời điểm/horizon → nguồn nhãn/dữ liệu → split phù hợp → pipeline và baseline → metric/tuning → test và phân tích lỗi → kết luận đúng bằng chứng. Không viết “dùng AI xử lý dữ liệu rồi chọn model tốt nhất” thay cho logic cụ thể.

|Dễ nhầm|Cách phân biệt đúng|
|---|---|
|Fit scaler toàn bảng rồi CV|Đã nhìn test; fit trong từng train fold|
|Scale biến=biến chuẩn|Scale đổi vị trí/độ lớn, không đổi mọi dạng phân phối|
|Entropy và self-information|Một cái là kỳ vọng, cái kia theo một kết quả|
|KL=metric|Không đối xứng/không thỏa mọi tiên đề metric|
|Spearman công thức không ties cho mọi dữ liệu|Có ties cần rank/correction phù hợp|
|CART entropy=C4.5|Tiêu chí giống chưa đủ cùng thuật toán|
|Maximal giữ mọi support|Không; closed giữ support qua closure tốt hơn|
|Confidence cao=luật tốt|Cần base rate, lift, count và mục tiêu|
|k-means giảm SSE=global optimum|Chỉ bảo đảm mỗi bước không tăng theo thiết kế|
|Một cụm/toàn noise vẫn silhouette|Metric không xác định, không gán số giả|
|Fuzzy membership=GMM posterior|Khác hàm mục tiêu/giả định|
|Anomaly=fraud|Score khác bằng chứng xác nhận|
|Test dùng nhiều lần vẫn độc lập|Test đã trở thành dữ liệu phát triển|
|R² âm là code sai|Hợp lệ khi SSE>SST|
|Importance=causal effect|Chỉ giải thích dự đoán theo thủ tục|

**Nguồn và cách dùng cùng bộ:** đề cương bản ký 08/2026; slide Chương 1 bổ sung 44 trang; slide Chương 1-5 của Lê Thanh Hoa lần lượt 36,32,46,80,38 trang; sách Han/Kamber/Pei ấn bản thứ ba, bản PDF copyright 2012 (tên file 2011; khác năm trong đề cương đã ghi ở bản đầy đủ). Code/dữ liệu từ Di Wu và cộng sự, commit `3104f0c`; hướng dẫn API theo môi trường đã thử của gói. Bản tra cứu này không thay thế ví dụ dài, chứng minh và output của bản 109 trang. Xem thêm bản tổng kết thuật toán để chọn phương pháp theo ứng dụng.
