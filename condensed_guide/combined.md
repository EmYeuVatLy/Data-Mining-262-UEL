# Bản chất khai phá dữ liệu và cách đặt bài toán

## KDD, khai phá và giá trị của mẫu

Khai phá dữ liệu tìm cấu trúc hoặc mô hình có ích từ dữ liệu. Trong quy trình khám phá tri thức (knowledge discovery in databases, KDD), khai phá là một bước cùng với làm sạch, tích hợp, lựa chọn, biến đổi, đánh giá và biểu diễn tri thức [@han]. Thực tế có thể dùng tên “data mining” cho cả quy trình; khi viết báo cáo cần nói rõ nghĩa. KDD là quá trình lặp: kết quả đánh giá có thể buộc quay lại định nghĩa nhãn hoặc đơn vị quan sát.

Giả sử cửa hàng hỏi tổng doanh thu tháng trước. Đây là một phép tổng hợp có định nghĩa sẵn. Nếu hỏi những tổ hợp mặt hàng hay được mua cùng, thuật toán tìm trong không gian tập mục. Nếu hỏi dự báo khách có quay lại tuần sau, phải định nghĩa tuần, khách đang hoạt động, thời điểm tính đặc trưng và tiêu chuẩn nhãn. Không có nhãn “quay lại” tự nhiên nếu dữ liệu chỉ chứa những người đã mua; thiếu người không quay lại tạo thiên lệch chọn mẫu.

Một mẫu thú vị cần xét tính mới, độ tin cậy, tính hữu dụng và khả năng hành động, không chỉ ý nghĩa thống kê. Luật “hầu hết khách mua sản phẩm phổ biến” có thể confidence cao nhưng không mới. Một điểm bất thường có thể là lỗi nhập liệu, sự kiện hiếm hợp lệ hoặc thay đổi nghiệp vụ. Không có thuật toán nào tự biến tính bất thường thành bằng chứng gian lận. Những câu chuyện bán lẻ phổ biến trong slide chỉ nên dùng làm minh họa khi chưa có nguồn kiểm chứng tình huống.

## CRISP-DM và hợp đồng phân tích

CRISP-DM gồm hiểu kinh doanh, hiểu dữ liệu, chuẩn bị, mô hình hóa, đánh giá và triển khai. So với KDD, nó nhấn mạnh bài toán kinh doanh và vòng đời sử dụng. Ví dụ spam: đầu vào là nội dung tin nhắn mới, đầu ra là nhãn/điểm đánh giá spam, độ trễ cần thấp, lỗi chặn nhầm tin quan trọng có chi phí khác bỏ sót quảng cáo. Accuracy 95% vô nghĩa nếu 95% dữ liệu là ham và mô hình luôn dự đoán ham.

Một hợp đồng phân tích nên ghi quần thể mục tiêu, thời điểm dự báo, kỳ hạn dự báo, đơn vị quan sát, nguồn nhãn, thông tin sẵn có, độ đo, mô hình đối chứng và điều kiện không được ngoại suy. Với nhà ở, “dự báo giá giao dịch cuối mỗi căn ở giai đoạn sau trong cùng khu vực” khác “định giá mọi căn chưa từng giao dịch”. Chỉ dữ liệu bán được quan sát có thể không đại diện nhà chưa bán. Đầu ra của mô hình không tự trở thành giá trị thị trường có thể giao dịch.

## Các loại dữ liệu và hệ thống

Dữ liệu quan hệ có bảng, khóa và quan hệ. Dữ liệu giao dịch chứa tập mục có độ dài thay đổi. Kho dữ liệu tích hợp lịch sử theo chủ đề và chiều phân tích. Chuỗi thời gian có thứ tự và phụ thuộc trễ; dữ liệu panel có cả thực thể lặp và thời gian. Văn bản thường có số chiều lớn và nhiều phần tử bằng 0; đồ thị có cạnh là thông tin cốt lõi; ảnh có cấu trúc không gian; dòng dữ liệu có thể không lưu hết. Chọn mô hình phải bắt đầu từ biểu diễn phù hợp, không từ tên thuật toán đang phổ biến.

Hệ khai phá có thể phân loại theo nguồn dữ liệu, loại tri thức tìm, kỹ thuật dùng, miền ứng dụng và mức tương tác. Góc nhìn cơ sở dữ liệu chú trọng truy vấn, lưu trữ và tính toán quy mô lớn; góc nhìn thống kê chú trọng biến thiên, giả định và sai số; góc nhìn học máy chú trọng tổng quát hóa và tối ưu. Một hệ hữu ích kết hợp cả ba. Ngay cả khi mô hình phù hợp, phép nối dữ liệu sai khóa vẫn làm kết quả phân tích sai.

Thách thức phương pháp gồm kiểm định nhiều giả thuyết khi thử rất nhiều mẫu; tính không đồng nhất và thiếu dữ liệu; tương tác với tri thức miền; tính tăng trưởng theo số dòng, chiều và số giá trị phân biệt; quyền riêng tư và khả năng giải thích. Tốc độ không chỉ là thời gian `.fit()`: cần tính đọc dữ liệu, tạo đặc trưng, lựa chọn siêu tham số, kiểm tra và vận hành. Dữ liệu lớn không bù được nhãn sai có hệ thống.

## Ví dụ và tự kiểm tra

LAB-KDD cho thấy số dòng Superstore, số đơn và số khách khác nhau. Nếu tính giá trị đơn trung bình bằng `Sales.mean()`, mẫu số là dòng hàng, không phải đơn. Công thức đúng cho trung bình giá trị đơn là tổng Sales chia số Order ID distinct, với điều kiện dữ liệu đã xác định đầy đủ dòng của mỗi đơn. Nếu một đơn bị thiếu dòng, không thể “sửa” bằng đổi thuật toán.

## Phân biệt các chức năng qua cùng một tình huống

Một siêu thị có bảng dòng hàng gồm mã đơn, mã khách, ngày, mặt hàng và doanh thu. Trước khi áp dụng thuật toán, cần đổi bảng này thành đúng đơn vị phân tích. Phân tích giỏ hàng phải gom các dòng cùng mã đơn; phân nhóm khách phải tổng hợp lịch sử theo khách; dự báo hủy đơn cần một nhãn riêng và thời điểm dự báo rõ ràng.

|Chức năng|Đầu ra cần tìm|Ví dụ và điều kiện|
|---|---|---|
|Đặc trưng hóa|Mô tả khái quát một lớp|Cơ cấu vùng của khách mua thường xuyên; mẫu số là khách thuộc lớp đó|
|So sánh lớp|Điểm khác nhau giữa các lớp|So khách quay lại với không quay lại trên cùng thời kỳ và cách đo|
|Luật kết hợp|Các tập mục xuất hiện cùng|Mua sữa có đi kèm bánh trong cùng giỏ; không diễn đạt thứ tự|
|Phân loại|Nhãn rời rạc của đối tượng mới|Đơn có hủy hay không; cần nhãn từ quá khứ|
|Hồi quy/dự báo|Giá trị số cần ước lượng|Doanh thu ngày mai; chia dữ liệu theo thời gian|
|Phân cụm|Các nhóm theo biểu diễn đã chọn|Nhóm khách theo tần suất, lần mua gần nhất và giá trị mua|
|Phát hiện ngoại lệ|Điểm khác cấu trúc thông thường|Đơn có số lượng rất lớn; cần xác minh trước khi gọi là lỗi|
|Phân tích tiến hóa|Xu hướng, chu kỳ và thay đổi|Mùa vụ bán hàng hoặc sự đổi quan hệ giữa giá và nhu cầu|

Trong KDD, chuỗi xử lý điển hình là **làm sạch → tích hợp → lựa chọn → biến đổi → khai phá → đánh giá mẫu → trình bày tri thức**. Không phải bài toán nào cũng cần đủ mọi bước theo một lượt cố định. Ví dụ, một luật có lift cao nhưng chỉ dựa trên hai giỏ cần được đánh giá về cỡ mẫu; nếu phát hiện hai giỏ là bản ghi trùng, phải quay về bước làm sạch và khai phá lại.

Một hệ khai phá thường có nguồn dữ liệu, bộ phục vụ cơ sở dữ liệu/kho dữ liệu, cơ sở tri thức miền, bộ máy khai phá, bộ đánh giá mẫu và giao diện người dùng. Cơ sở tri thức có thể chứa phân cấp sản phẩm và ngưỡng quan tâm; bộ đánh giá dùng chúng để sàng lọc kết quả. Kiến trúc này giải thích vì sao thuật toán chỉ là một thành phần của hệ thống.

## Bổ sung bản đồ lĩnh vực và cách đọc các ví dụ trong slide

Theo góc nhìn lịch sử trong slide giới thiệu, tri thức khoa học được hình thành qua thực nghiệm, lý thuyết, mô phỏng tính toán và nghiên cứu dựa trên dữ liệu. Đây là cách khái quát sự phát triển, không có nghĩa phương pháp sau thay thế phương pháp trước. Công nghệ lưu trữ, mô hình quan hệ, kho dữ liệu, web và xử lý phân tán tạo điều kiện cho khai phá ở quy mô lớn; một dự án khai phá nhỏ vẫn có thể làm trực tiếp trên dữ liệu phù hợp mà không cần xây kho dữ liệu trước.

Theo đề cương, CLO1 yêu cầu giải thích khái niệm/quy trình; CLO2 vận dụng phương pháp; CLO3 dùng công cụ; CLO4 phân tích, đánh giá và lựa chọn; CLO5 làm việc nhóm, báo cáo và thuyết trình dự án. Vì vậy học thuộc định nghĩa chỉ đáp ứng một phần: cần tính được ví dụ, chạy và giải thích code, bảo vệ thiết kế đánh giá và trình bày kết luận bằng bằng chứng.

Trong hệ thống trí tuệ doanh nghiệp (BI), nguồn dữ liệu được tích hợp và chuẩn bị để phục vụ truy vấn, báo cáo, khám phá, mô hình hóa, trực quan và ra quyết định. Khai phá tạo bằng chứng cho quyết định; người sử dụng vẫn phải cân nhắc mục tiêu, chi phí và bối cảnh. Công cụ tìm kiếm sử dụng truy xuất để trả tài liệu theo truy vấn, đồng thời có thể dùng khai phá để học xếp hạng hoặc cá nhân hóa. Vì vậy cần phân biệt **tác vụ đang xét**, thay vì gắn một nhãn duy nhất cho toàn bộ sản phẩm.

Dữ liệu có cấu trúc thường có schema rõ; bán cấu trúc như JSON/XML có cấu trúc linh hoạt thể hiện bằng trường hoặc thẻ; phi cấu trúc như văn bản tự do, ảnh và âm thanh cần bước biểu diễn phù hợp. Một email có phần header có cấu trúc và nội dung văn bản tự do. Thuộc tính rời rạc có miền đếm được, thuộc tính liên tục được mô hình hóa trên một khoảng; việc làm tròn khi lưu không tự đổi bản chất đại lượng đo. Không đồng nhất cách lưu dữ liệu với thang đo của biến.

Python/R là nhóm công cụ lập trình; Weka, Orange và KNIME là ví dụ giao diện quy trình; các hệ doanh nghiệp và BI hỗ trợ quản lý, triển khai hoặc báo cáo theo năng lực riêng. TensorFlow/PyTorch phục vụ mạng nơ-ron và tính đạo hàm tự động; NumPy/scikit-learn thích hợp để học cơ chế và các mô hình bảng. Tên công cụ không chứng minh chất lượng phân tích. Khi lựa chọn cần xét khả năng tái lập, dữ liệu, quy mô, tích hợp và chi phí thực tế.

**Ví dụ Saigon Bean trong slide S01.** Slide mô tả chuỗi giả định có 97.727 dòng hàng và 51.253 đơn. Số mặt hàng/dòng hàng trung bình trên một đơn được minh họa bằng $97\,727/51\,253\approx1.9068$; đây chưa phải số loại sản phẩm phân biệt mỗi giỏ nếu một mặt hàng có nhiều dòng. Hai con số không thay cho dữ liệu gốc và không được dùng để nhận rằng notebook đã chạy bộ dữ liệu Saigon Bean. Muốn tìm combo phải gom theo mã đơn; muốn phân nhóm cửa hàng cần tổng hợp theo cửa hàng và thời điểm; muốn dự báo rời bỏ cần lịch sử khách cùng định nghĩa nhãn tương lai.

Giải bài phân biệt tác vụ của slide: tổng doanh thu một cửa hàng theo kỳ là truy vấn/tổng hợp; bảng doanh thu theo quận và quý là báo cáo đa chiều; tìm tổ hợp hàng cần khám phá hoặc cửa hàng có đường bán khác thường là khai phá. Nếu chỉ đếm một cặp hàng đã chỉ định, phép đếm tự nó vẫn là một truy vấn có sẵn. Hai người dùng cùng thuật toán có thể khác kết quả vì khác đơn vị quan sát, cách xử lý thiếu, biểu diễn, tham số hoặc seed. Cần mô tả những lựa chọn đó trước khi cho rằng một người tính sai.

# Xác suất, đại số tuyến tính và tối ưu

**Ký hiệu trong chương.** n là số quan sát, d là số đặc trưng; X có n hàng và d cột. Vector w chứa các hệ số, b là hệ số chặn; khi đưa cột 1 vào X thì b có thể được gộp vào w. L là hàm mất mát, $\eta>0$ là tốc độ học, $\alpha$ là mức phạt theo quy ước mục tiêu. $\mu,\sigma^2$ chỉ trung bình và phương sai quần thể; $\bar x,s^2$ thường dùng cho các đại lượng tính từ mẫu. S là ma trận hiệp phương sai; $\lambda$ là trị riêng, $\Sigma$ trong SVD là ma trận các giá trị kỳ dị, không phải dấu tổng $\sum$.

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

## Theo dõi một bước tối ưu bằng bảng tính

Xét ba cặp $(x,y)=(1,2),(2,4),(3,6)$ và mô hình $\hat y=b+wx$. Tại $(b,w)=(0,0)$, các phần dư $\hat y-y$ lần lượt là $-2,-4,-6$. Vì loss lấy trung bình với hệ số $1/2$, gradient hệ số chặn là trung bình phần dư, còn gradient hệ số góc là trung bình phần dư nhân x.

|x|y|Phần dư ban đầu|x nhân phần dư|Dự đoán sau cập nhật|
|---|---|---|---|---|
|1|2|-2|-2|1.33333|
|2|4|-4|-8|2.26667|
|3|6|-6|-18|3.20000|

Do đó $\partial L/\partial b=-12/3=-4$ và $\partial L/\partial w=-28/3$. Với $\eta=0.1$, ta có $b_1=0.4$, $w_1=14/15$. Thay các dự đoán mới vào cùng định nghĩa loss cho $L_1=1.88148148$, thấp hơn $L_0=28/3$. So sánh chỉ hợp lệ vì hai lần dùng cùng dữ liệu, cùng hệ số chuẩn hóa và cùng hàm mục tiêu.

Đối với dữ liệu đã tâm hóa, một hướng đơn vị v cho tọa độ chiếu $z_i=x_i^Tv$. Phương sai của tọa độ chiếu là $v^TSv$; đây là cầu nối giữa đại số tuyến tính và PCA. Trong hồi quy, gradient dùng tích $X^Te$ để gom ảnh hưởng của từng đặc trưng lên sai số. Hiểu hai phép nhân ma trận này giúp đọc được phần lớn công thức triển khai phía sau.

# Hiểu dữ liệu, thống kê và phụ thuộc

**Ký hiệu trong chương.** n là số cặp quan sát, r là tương quan Pearson; $\rho$ có thể chỉ Spearman hoặc tham số Gaussian copula theo từng mục. Trong Minkowski, p là bậc chuẩn với p≥1; trong entropy, $p_i$ lại là xác suất nhóm i và các xác suất cộng bằng 1. P,Q là hai phân phối khi tính cross-entropy/KL. $F_X,F_Y$ là hàm phân phối biên, C là copula, c là mật độ copula, $\theta$ là tham số họ copula. Q1,Q3 là các tứ phân vị, không phải phân phối Q.

## Thang đo quyết định phép tính có nghĩa

Thang định danh (nominal) chỉ phân biệt các nhóm, như mã vùng. Thang thứ bậc (ordinal) có thứ tự nhưng chưa định lượng khoảng cách, như hài lòng thấp/vừa/cao. Thang khoảng (interval) có khoảng chênh lệch bằng nhau nhưng mốc 0 quy ước; thang tỷ lệ (ratio) có mốc 0 thực và phép so tỷ số có ý nghĩa. Đọc mã bưu chính thành số nguyên không làm nó thành đại lượng liên tục; mã lớp 0,1,2 cũng không có nghĩa khoảng cách lớp 0–2 gấp đôi khoảng cách 0–1.

Phân loại theo cấu trúc khác thang đo: cross-section là nhiều đối tượng trong một lát; time series là chuỗi một đối tượng qua thời gian; panel là nhiều đối tượng lặp. Nguồn sơ cấp/thứ cấp nói cách thu thập, không quyết định dữ liệu sạch hay đáng tin. Cần kiểm toán coverage, đơn vị, khung lấy mẫu, cơ chế thiếu dữ liệu và thời điểm cập nhật.

## Thống kê mô tả và trực quan hóa

Trung bình, trung vị và mốt là ba khái niệm khác nhau. Dữ liệu nhiều mốt có thể biểu thị hỗn hợp nhóm. Quantile phụ thuộc quy tắc nội suy; do đó khi tính IQR từ mẫu nhỏ cần thống nhất phương pháp. Histogram nhạy bề rộng bin, mật độ không phải xác suất tại một điểm; boxplot nén thông tin nhưng che cấu trúc nhiều mốt. Scatter cần alpha hoặc lấy mẫu khi chồng điểm; log thang đo thay đổi cách đọc khoảng cách.

Pearson đo liên hệ tuyến tính: $r=\sum_i(x_i-\bar x)(y_i-\bar y)/\sqrt{\sum_i(x_i-\bar x)^2\sum_i(y_i-\bar y)^2}$. Tính hệ số không đòi phân phối chuẩn; các kiểm định và khoảng tin cậy cổ điển có giả định bổ sung. $r=0$ không loại quan hệ phi tuyến: với X đối xứng quanh 0 và Y=X², tương quan có thể bằng 0 dù Y được xác định hoàn toàn bởi X.

Spearman là Pearson của hạng. Công thức $1-6\sum_i d_i^2/[n(n^2-1)]$ áp trực tiếp khi không có hạng trùng; có ties phải dùng average ranks và tương quan hoặc hiệu chỉnh đúng. Ngưỡng “0.8 mạnh” trong slide là quy ước minh họa, không quy luật mọi lĩnh vực. Tương quan cao không chứng minh hai đặc trưng tương đương hoặc một biến gây biến kia.

Nghịch lý Simpson trong LAB-DIST: nhóm A có 81/87 thành công ở nhóm easy và 192/263 ở hard; B là 234/270 và 55/80. A tốt hơn trong từng nhóm, nhưng gộp A=273/350 còn B=289/350. Tỷ trọng nhóm thay đổi làm đảo kết luận. Không tự chọn cách phân tầng theo kết quả muốn có; cần mô hình nguyên nhân và thiết kế nghiên cứu phù hợp.

## Khoảng cách và độ tương đồng

Với $p\ge 1$, khoảng cách Minkowski: $d_p(x,y)=(\sum_j|x_j-y_j|^p)^{1/p}$, p=1 là Manhattan, p=2 Euclidean, p tiến vô cùng là Chebyshev. Biến tiền có độ lớn hàng trăm nghìn có thể lấn át biến số phòng chỉ có vài đơn vị trong phép tính khoảng cách. Khoảng cách Mahalanobis dùng hiệp phương sai nghịch đảo để xét hướng và tương quan, nhưng hiệp phương sai kém điều kiện hoặc d lớn hơn n làm ước lượng khó; cần điều chuẩn.

Cosine là $x^Ty/(\|x\|\|y\|)$, hữu ích cho văn bản thưa khi hướng quan trọng hơn độ dài. Không định nghĩa cho vector 0 nếu chưa có quy ước. Jaccard của hai tập là giao/hợp và bỏ đồng vắng mặt; với giỏ hàng, hai người đều không mua hàng nghìn món không nên tự động coi rất giống nhau. Simple matching lại coi 0-0 có thông tin, phù hợp ngữ cảnh khác.

Gower gộp các khoảng cách từng thuộc tính sau chuẩn hóa theo khoảng biến thiên hoặc mức phân loại, dùng trọng số chỉ trên thuộc tính có quan sát. Ví dụ tuổi 20 và 40 với khoảng biến thiên 40 cho khoảng cách 0.5; vùng khác nhau cho 1; trung bình là 0.75. Ordinal cần ánh xạ thứ hạng và thang đo có giải thích, không coi mọi mức cách đều nếu không chấp nhận giả định đó. Khi khoảng biến thiên=0, cột không đóng góp hoặc được xử lý riêng.

Lời nguyền số chiều có nhiều mặt: thể tích không gian tăng, dữ liệu thưa, láng giềng khó xác định, khoảng cách gần/xa có thể tập trung. Thêm các cột nhiễu có thể phá silhouette ngay khi cấu trúc 2D không đổi. Giảm chiều phải dựa vào mục tiêu; PCA giữ phương sai không bảo đảm giữ thông tin phân loại ít phương sai.

## Entropy, cross-entropy và KL

Self-information của một kết quả có xác suất p là $-\log_2 p$; entropy là kỳ vọng của self-information, $H(P)=-\sum_i p_i\log_2p_i$. Một sự kiện hiếm có self-information cao, nhưng không có nghĩa một phân phối hầu như luôn cho cùng kết quả có entropy cao. Entropy cực đại bằng log₂m với m kết quả đồng xác suất. Dùng quy ước $0\log 0=0$.

Cross-entropy $H(P,Q)=-\sum_i p_i\log q_i$ đo chi phí kỳ vọng khi P là phân phối đúng còn Q dùng để mã hóa/mô hình hóa. $D_{KL}(P\|Q)=\sum_i p_i\log(p_i/q_i)=H(P,Q)-H(P)$, không đối xứng và không thỏa bất đẳng thức tam giác. Nếu p>0 nhưng q=0, KL vô hạn. KL là độ phân kỳ, không phải một metric khoảng cách.

Cho P=(0.5,0.5), Q=(0.9,0.1), H(P)=1 bit, cross-entropy khoảng 1.737 và KL khoảng 0.737 bit. Đảo P,Q cho kết quả khác. Entropy thị phần mô tả độ phân tán, nhưng entropy cao không tự chứng minh cạnh tranh hoàn hảo; cấu trúc ngành, rào cản và hành vi cần bằng chứng khác. KL ước lượng từ histogram nhạy bin và làm trơn.

## Copula và phụ thuộc đuôi

Theo biểu diễn Sklar, $F_{XY}(x,y)=C(F_X(x),F_Y(y))$. Với biên liên tục, copula xác định duy nhất trên miền liên quan. Với biên rời rạc, tính duy nhất không còn theo cùng nghĩa. Khi có mật độ đủ trơn: $f_{XY}=f_X f_Y c(F_X,F_Y)$; công thức mật độ này không áp máy móc cho biến rời rạc. Copula mô tả phụ thuộc, không thay thế ước lượng biên hoặc thẩm định dữ liệu.

Gaussian copula là $C_\rho(u,v)=\Phi_\rho(\Phi^{-1}(u),\Phi^{-1}(v))$. Với $|\rho|<1$, hệ số phụ thuộc đuôi tiệm cận bằng 0, nhưng đồng xuất hiện cực trị ở ngưỡng hữu hạn vẫn có thể lớn. Clayton với theta>0: $C=(u^{-\theta}+v^{-\theta}-1)^{-1/\theta}$, phụ thuộc đuôi dưới $\lambda_L=2^{-1/\theta}$ và đuôi trên 0. Gumbel với theta≥1: $C=\exp\{-[( -\log u)^\theta+(-\log v)^\theta]^{1/\theta}\}$, đuôi trên $\lambda_U=2-2^{1/\theta}$ và đuôi dưới 0, trừ các giới hạn suy biến cần xét riêng.

Tại theta=1, Gumbel là độc lập vì $\exp(\log u+\log v)=uv$. Với theta=2, Clayton có lambda dưới khoảng 0.7071 còn Gumbel có lambda trên khoảng 0.5858. LAB-COPULA mô phỏng Gaussian copula và đổi biên sang lognormal/exponential. Giữ cùng copula không giữ Pearson giữa biến gốc; phụ thuộc thứ hạng là góc nhìn khác. Chọn họ copula phải dựa dữ liệu và kiểm tra độ phù hợp, không chỉ vì câu chuyện “sụp đổ cùng nhau”.

## Bổ sung các thống kê và khoảng cách thường dùng trong bài thi

Với trọng số $w_i\geq0$ và tổng trọng số dương, trung bình có trọng số là $\bar x_w=\sum_iw_ix_i/\sum_iw_i$. Trung vị là phân vị 0.5; mốt là giá trị xuất hiện nhiều nhất và có thể không duy nhất. Khoảng biến thiên bằng max trừ min; IQR bằng Q3 trừ Q1. Bộ năm số gồm min, Q1, median, Q3, max. Không nhầm hai giá trị ngoài cùng của bộ năm số với đầu râu boxplot: đầu râu thường là quan sát xa nhất còn nằm trong hàng rào Tukey.

Với dữ liệu chia lớp có tần số $f_j$, có thể xấp xỉ trung bình bằng trung điểm lớp nhân tần số. Xấp xỉ trung vị trong lớp chứa vị trí giữa dùng $L+[(n/2-F)/f]h$, trong đó L là cận dưới lớp trung vị, F là tần số tích lũy trước lớp, f là tần số lớp và h là bề rộng lớp. Công thức giả định nội suy đều trong lớp; không biến số liệu nhóm thành các quan sát chính xác.

Đối với thuộc tính nhị phân, đặt a là số vị trí cùng bằng 1, b là 1-0, c là 0-1, d là cùng bằng 0. Simple matching similarity bằng $(a+d)/(a+b+c+d)$, còn Jaccard bằng $a/(a+b+c)$. Ví dụ hai vector $(1,0,1,0)$ và $(1,1,0,0)$ có a=b=c=d=1: simple matching=1/2, Jaccard=1/3. Khác biệt xuất phát từ việc có tính sự cùng vắng mặt hay không.

Mahalanobis có dạng $\sqrt{(x-y)^TS^{-1}(x-y)}$. Nếu hai cột có tương quan mạnh, một dịch chuyển dọc theo hướng biến thiên phổ biến bị xem là ít bất thường hơn dịch chuyển ngang hướng đó. Với thuộc tính thứ bậc có M mức, một cách mã hóa là $z=(r-1)/(M-1)$; phải công bố rằng các khoảng hạng được coi ngang nhau khi dùng z trong khoảng cách.

Hai hệ số phụ thuộc đuôi có định nghĩa
$$\lambda_L=\lim_{u\downarrow0}P(U\leq u\mid V\leq u),\qquad
\lambda_U=\lim_{u\uparrow1}P(U>u\mid V>u).$$
Ở đây U,V có biên đều trên (0,1). Chúng mô tả hành vi ở giới hạn đuôi, khác xác suất đồng vượt một ngưỡng hữu hạn. Vì vậy Gaussian copula có hệ số đuôi bằng 0 trong trường hợp không suy biến vẫn có thể tạo nhiều lần cùng vượt một ngưỡng cụ thể.

## Độ lệch, kurtosis và các biểu đồ còn lại trong slide

Đặt $m_r=n^{-1}\sum_i(x_i-\bar x)^r$ là moment trung tâm bậc r của mẫu theo mẫu số n. Khi $m_2>0$, độ lệch moment là $g_1=m_3/m_2^{3/2}$; kurtosis Pearson là $b_2=m_4/m_2^2$, còn excess kurtosis là $g_2=b_2-3$. Đây là quy ước moment; các ước lượng có hiệu chỉnh cỡ mẫu có thể cho số khác. Phân phối chuẩn có kurtosis Pearson bằng 3 và excess bằng 0. Độ lệch dương thường biểu thị đuôi dài về phía giá trị lớn; kurtosis liên quan mức nặng của đuôi và ngoại lệ, không chỉ độ nhọn ở đỉnh.

Với mẫu (1,2,3), $\bar x=2$, $m_2=2/3$, $m_3=0$, $m_4=2/3$. Suy ra $g_1=0$, $b_2=1.5$, $g_2=-1.5$. Mẫu nhỏ có độ lệch bằng 0 chưa chứng minh phân phối gốc chuẩn. Jarque–Bera dùng $JB=n[g_1^2+g_2^2/4]/6$, so xấp xỉ chi-bình phương hai bậc tự do trong điều kiện thích hợp; không áp kết luận tiệm cận đáng tin cho ví dụ chỉ có ba điểm.

|Biểu đồ|Cách đọc và mục đích|Điều cần tránh|
|---|---|---|
|Cột/tròn|So tần số, tỷ trọng các nhóm cùng mẫu số|Không dùng histogram thay biểu đồ cột cho mã phân loại|
|Đường/spaghetti|Một đường theo thời gian cho mỗi thực thể|Không nối các thực thể khác nhau thành một chuỗi thời gian|
|Scatter theo nhóm/ma trận scatter|So quan hệ từng cặp và sự khác nhau giữa nhóm|Không kết luận nhân quả hoặc đa cộng tuyến chỉ từ một hình|
|Heatmap tương quan|Đọc dấu và độ lớn theo chú giải màu|Màu đậm không luôn là tương quan dương hoặc mạnh|
|Phần dư theo dự đoán|Nhìn độ cong, độ phân tán, điểm nổi bật|Phân tán quanh 0 chưa chứng minh mọi giả định đều đúng|
|Quantile/Q–Q|So vị trí phân vị hoặc hai hệ phân vị|Đường thẳng trên Q–Q phụ thuộc phân phối tham chiếu|

Biểu đồ phần dư dùng $e_i=y_i-\hat y_i$. Dạng phễu gợi phương sai thay đổi; dạng cong gợi phần trung bình chưa được mô hình hóa đầy đủ; phải kiểm tra thêm trước kết luận. Sách còn giới thiệu trực quan theo pixel, phép chiếu hình học như trục song song, biểu tượng như hình sao và phân cấp như treemap. Đây là các cách bố trí thông tin nhiều chiều; trực quan hóa tương tác kết hợp lọc, đổi mức chi tiết và xem mô hình giúp người học kiểm tra mẫu.

## Tính Pearson, Spearman và kiểm định liên hệ theo từng bước

Với x=(1,2,3), y=(1,3,2), hai trung bình đều bằng 2. Tổng tích độ lệch bằng $(-1)(-1)+0(1)+1(0)=1$; hai tổng bình phương độ lệch đều bằng 2. Pearson vì vậy bằng $1/\sqrt{2\times2}=0.5$. Các hạng của x là (1,2,3), của y là (1,3,2), hiệu hạng (0,-1,1), tổng bình phương hiệu bằng 2; Spearman bằng $1-6(2)/[3(3^2-1)]=0.5$. Khi có hạng trùng, xếp hạng trung bình rồi tính Pearson trên hạng; không dùng nguyên công thức không có ties.

Với hai biến phân loại, bảng liên hợp có số đếm quan sát $O_{ab}$ tại hàng a, cột b. Dưới giả thuyết độc lập, số đếm kỳ vọng là $E_{ab}=n_{a+}n_{+b}/n$, với $n_{a+}$ là tổng hàng, $n_{+b}$ là tổng cột. Thống kê Pearson là
$$\chi^2=\sum_{a=1}^{R}\sum_{b=1}^{C}\frac{(O_{ab}-E_{ab})^2}{E_{ab}},\qquad df=(R-1)(C-1).$$
R,C ở đây là số hàng và số cột, khác ký hiệu copula C. Số đếm phải đến từ đơn vị quan sát độc lập theo thiết kế. Xấp xỉ chi-bình phương có thể kém khi các ô kỳ vọng quá nhỏ; kiểm định chính xác hoặc mô phỏng phù hợp có thể cần thiết. Không diễn giải một p-value nhỏ thành hai biến trùng nghĩa hoặc một biến gây biến kia.

Ví dụ bảng quan sát là $\begin{bmatrix}30&10\\10&30\end{bmatrix}$. Tổng hàng/cột đều 40, n=80, nên mỗi ô kỳ vọng bằng $40\times40/80=20$. Mỗi đóng góp bằng $10^2/20=5$, cộng bốn ô được $\chi^2=20$, df=1. Ví dụ này dùng Pearson **không hiệu chỉnh liên tục**; một số phần mềm mặc định hiệu chỉnh Yates ở bảng 2×2 nên có thể cho số khác. Cramér $V=\sqrt{\chi^2/[n\min(R-1,C-1)]}=0.5$ tóm tắt cường độ liên hệ theo quy ước này; nó không chỉ hướng liên hệ.

## Đọc copula và entropy mà không nhầm đại lượng

Trong công thức Sklar, $F_X(x)=P(X\leq x)$ và $F_Y(y)=P(Y\leq y)$ là CDF biên; u,v là **giá trị CDF**, không phải giá trị x,y gốc. $\Phi$ là CDF chuẩn tắc, $\Phi^{-1}$ là hàm phân vị, $\Phi_\rho$ là CDF chuẩn hai biến có tham số tương quan $\rho$. Khi các đạo hàm tồn tại, mật độ copula là $c(u,v)=\partial^2C(u,v)/(\partial u\partial v)$; chữ thường c khác chữ hoa C.

Tại u=v=1/2, Gaussian copula với $\rho=0$ cho $C=uv=1/4$. Clayton với $\theta=2$ cho $C=(4+4-1)^{-1/2}=1/\sqrt7\approx0.377964$. Gumbel với $\theta=2$ cho $C=\exp[-\sqrt{2(\ln2)^2}]=2^{-\sqrt2}\approx0.375214$. Đó là xác suất **đồng thời dưới hai phân vị giữa** theo mỗi mô hình, không phải mật độ hay hệ số phụ thuộc đuôi. Ước lượng hợp lý cực đại dùng tổng log mật độ tại dữ liệu; phải kiểm tra biên, miền tham số và độ phù hợp, thay vì chọn họ chỉ theo câu chuyện ứng dụng.

Đối với thị phần $s_j\geq0$, tổng $s_j=1$, entropy thị phần là $-\sum_j s_j\log_2s_j$, còn $HHI=\sum_j s_j^2$. Bốn doanh nghiệp chia đều có H=2 bit và HHI=0.25; một doanh nghiệp chiếm toàn bộ có H=0 và HHI=1. Nếu thị phần viết theo phần trăm thì HHI có thang 0–10.000. Đây là các phép đo phân bố thị phần; tính cạnh tranh còn phụ thuộc rào cản và hành vi thị trường.

Với $D_{KL}(P\|Q)$, P là phân phối lấy kỳ vọng, Q là phân phối dùng để xấp xỉ P. Công thức không đổi vì cách nói “từ P đến Q” hay “từ Q đến P”; hãy xác định trực tiếp vai trò P,Q. Với P=(0.5,0.5), Q=(0.9,0.1), hai đóng góp KL là $0.5\log_2(0.5/0.9)$ và $0.5\log_2(0.5/0.1)$, tổng khoảng 0.736966 bit. Một đóng góp riêng có thể âm trong khi tổng KL luôn không âm.

Với hai vector không âm, Tanimoto tổng quát có thể viết $s_T(x,y)=x^Ty/(\|x\|^2+\|y\|^2-x^Ty)$ khi mẫu số dương. Nếu x,y nhị phân, công thức trở thành Jaccard. Cosine chỉ dùng tích vô hướng chia tích độ dài nên không trùng Tanimoto nói chung. Các phép đo chỉ có ý nghĩa sau khi xử lý vector 0, miền giá trị và đặc điểm thuộc tính phù hợp.

# Python và hệ thư viện cho khai phá dữ liệu

## Hệ thống kiểu, hàm và vector hóa

Python list chứa tham chiếu đến đối tượng, NumPy ndarray là mảng có kiểu phần tử (dtype) và kích thước theo trục (shape). `a*b` của ndarray là nhân từng phần tử; `a@b` là nhân ma trận. Broadcasting so từ chiều cuối: hai kích thước phải bằng nhau hoặc một bằng 1 [@numpy]. Với X shape (n,d), `X-X.mean(axis=0)` trừ trung bình từng cột; `axis=1` cho vector (n,) có thể không được mở rộng theo đúng trục mong muốn, cần `keepdims=True` khi trừ theo hàng.

Slice NumPy thường là view chia sẻ bộ nhớ; advanced indexing thường trả copy. Khi muốn sửa độc lập, `.copy()` tường minh. pandas Series có index, phép toán tự căn chỉnh nhãn; ghép hai Series khác index có thể sinh NaN dù cùng độ dài. Không gán bằng chained indexing; dùng `.loc[mask, column]` để ý định rõ và tương thích thay đổi copy-on-write. Dtype object thường báo trộn số và chuỗi, cần kiểm tra trước khi model nhận dữ liệu.

Hàm nên nhận dữ liệu qua tham số và trả kết quả, không âm thầm dựa vào biến toàn cục. Trong notebook, state ẩn là nguồn lỗi: chạy cell cuối sau khi đã chạy một phiên cũ có thể thành công dù Run all mới sẽ thất bại. Vì vậy bản bàn giao chạy từ kernel và thư mục sạch. Random generator cục bộ tốt hơn liên tục thay global seed của thư viện không liên quan.

## Đọc dữ liệu, groupby, merge và pivot

`read_csv` đọc dấu phân cách ngoài ô, không tự hiểu rằng chuỗi trong cột Transaction là danh sách mặt hàng. `read_excel` cần engine như openpyxl; Excel có thể chứa header lệch, ô merge hoặc dòng tổng, nên luôn xem schema và vài hàng. Date parsing cần format rõ khi có thể: 01/02 dễ bị hiểu là ngày 1 tháng 2 hoặc ngày 2 tháng 1.

`groupby` tạo các nhóm theo khóa rồi aggregate; `transform` trả kết quả theo từng hàng gốc để tính tỷ trọng nhóm. `pivot` đòi cặp khóa duy nhất; `pivot_table` có aggregate nên có thể che dữ liệu trùng nếu dùng mà không kiểm tra. Merge many-to-many tạo tích các cặp khớp: hai dòng A ở trái và ba dòng A ở phải sinh sáu dòng. Dùng `validate='many_to_one'` khi dimension phải duy nhất [@pandas]. Không loại duplicate khóa một cách mù quáng để ép merge chạy.

Trong LAB-OLAP, dimension sản phẩm dùng tổ hợp thuộc tính thực có trong bản dữ liệu cố định. Đây là lựa chọn cho bài học, không thay thiết kế slowly changing dimension trong hệ thực tế. Kiểm tra số dòng và tổng measure trước/sau join là các bất biến quan trọng. Nếu key thiếu, left join giữ dòng nhưng thêm null dimension; inner join có thể âm thầm mất doanh thu.

## Vai trò từng thư viện

NumPy cung cấp ndarray, vector hóa và đại số tuyến tính; pandas quản lý bảng có nhãn; SciPy có khoảng cách, phân phối xác suất, kiểm định và linkage; Matplotlib là lớp figure/axes để điều khiển biểu đồ; Seaborn hỗ trợ thống kê trực quan theo DataFrame. Biểu đồ Seaborn có thể aggregate ngầm, nên biết hàm đang vẽ raw observations, estimator hay khoảng bất định.

scikit-learn dùng giao diện estimator: `fit` học, `transform` đổi biểu diễn, `predict` cho nhãn/giá trị, `decision_function` cho điểm đánh giá, `predict_proba` cho xác suất ước lượng. Điểm đánh giá không tự là xác suất. Pipeline bảo đảm cùng chuỗi biến đổi khi dự đoán và CV; ColumnTransformer xử lý nhóm cột khác nhau. mlxtend hỗ trợ transaction encoding và frequent patterns; API `association_rules` được giữ ở phiên bản đã thử [@mlxtend]. openpyxl đọc workbook, NetworkX xử lý graph; SQLite thuộc thư viện chuẩn Python, không cần máy chủ.

`n_jobs` không luôn làm nhanh hơn vì overhead và tranh chấp luồng. Mảng khoảng cách (n,n) dùng O(n²) bộ nhớ; n=100,000 cần khoảng 80 GB chỉ cho float64 matrix. Không gọi cdist trên toàn dữ liệu lớn vì thấy code ví dụ nhỏ chạy được. Dùng chunking, neighbor index phù hợp, MiniBatch hoặc biểu diễn thưa khi cần. Bản giáo dục ưu tiên nhìn rõ cơ chế trên mẫu nhỏ, không tuyên bố có khả năng production.

## Ví dụ đọc mảng và bảng trước khi đọc mô hình

Cho `X=np.array([[1.,2.],[3.,4.],[5.,6.]])`, shape của X là (3,2). `X.mean(axis=0)` trả (3,4), tức trung bình hai cột. Sau trừ trung bình, ba hàng là (-2,-2), (0,0), (2,2). `X.mean(axis=1,keepdims=True)` trả ma trận cột (1.5,3.5,5.5); giữ trục kích thước 1 giúp trừ đúng trung bình từng hàng.

Nếu `y` có shape (3,1) còn `pred` có shape (3,), phép trừ không so ba cặp tương ứng mà tạo chín hiệu theo broadcasting. Code vẫn chạy nên đây là lỗi logic khó thấy. Trước tính loss, cần bảo đảm cùng shape và cùng thứ tự đối tượng. Trên pandas, còn phải bảo đảm index căn chỉnh đúng.

Giả sử đơn A có hai dòng doanh thu 100 và 200, đơn B có một dòng 900. `Sales.mean()` cho 400 trên một dòng hàng; `groupby('Order_ID').Sales.sum().mean()` cho 600 trên một đơn. Hai kết quả đều được tính đúng bằng phần mềm nhưng trả lời hai câu hỏi khác nhau. Đây là lý do phải viết đơn vị phân tích trước khi chọn hàm tổng hợp.

# Tiền xử lý và giảm chiều

**Ký hiệu trong chương.** $\mu_{train},\sigma_{train}$ và min/max train là các đại lượng học trên phần huấn luyện. Trong PCA, $X_c$ là dữ liệu đã trừ trung bình, S là hiệp phương sai, v là một hướng đơn vị, $V_k$ chứa k hướng chính, Z là tọa độ chiếu và $\hat X$ là tái tạo. $\lambda_j$ là phương sai theo hướng chính j; $\sigma_j$ trong SVD là giá trị kỳ dị, không phải độ lệch chuẩn của cột j. IQR và MAD được định nghĩa riêng trước khi dùng.

## Chất lượng dữ liệu là tính phù hợp cho mục tiêu

Chất lượng dữ liệu bao gồm độ chính xác, tính đầy đủ, tính nhất quán, tính kịp thời và khả năng diễn giải [@han]. Một bảng đủ ô nhưng dùng định nghĩa doanh thu khác nhau giữa chi nhánh vẫn không nhất quán. Một bản ghi cực trị chính xác không cần “làm sạch” chỉ vì nó phá phân phối chuẩn. Trước mọi sửa đổi, lưu dữ liệu gốc, ghi quy tắc và số dòng bị ảnh hưởng; sau sửa, kiểm tra bất biến như khóa, tổng lượng hoặc miền giá trị.

Thiếu hoàn toàn ngẫu nhiên (MCAR), thiếu phụ thuộc biến quan sát (MAR) và thiếu phụ thuộc chính giá trị thiếu chưa quan sát (MNAR) là các giả định về cơ chế. Tỷ lệ thiếu dưới 5% không bảo đảm xóa dòng không thiên lệch. Ví dụ thu nhập cao hay từ chối trả lời: dù chỉ 3% thiếu, phân tích các dòng đầy đủ có thể làm lệch đuôi trên. Không có ngưỡng tỷ lệ phổ quát cho xóa cột hay xóa dòng.

Điền bằng trung bình giữ trung bình của phần quan sát nhưng giảm phương sai và phá hiệp phương sai; median bền với cực trị hơn nhưng vẫn không phục hồi bất định. Thêm biến chỉ báo thiếu có thể hữu ích nếu việc thiếu mang tín hiệu, nhưng cũng có thể khai thác quy trình thu thập không ổn định. KNN hoặc iterative imputation phải fit trong tập huấn luyện, có chi phí và giả định riêng. Multiple imputation phục vụ suy luận với bất định, khác đơn giản điền một bảng hoàn chỉnh để dự đoán.

Ví dụ cột (10,20,missing,30): trung bình phần quan sát bằng 20, điền ra (10,20,20,30). Trung bình vẫn 20 nhưng phương sai n đổi từ 200/3 của ba điểm thành 50 của bốn điểm; đây là thêm một giá trị ở tâm, không phải tạo thêm thông tin độc lập. Khi báo cáo mô hình, không tính mẫu số như thể mọi giá trị imputed được đo trực tiếp.

## Ngoại lệ, nhiễu và tích hợp

IQR=Q3-Q1; hàng rào Tukey là Q1-1.5IQR và Q3+1.5IQR. Z-score dùng trung bình và độ lệch chuẩn nên chính điểm ngoại lệ có thể đẩy ngưỡng; robust z-score dùng median/MAD có thể phù hợp hơn, nhưng cần xử lý MAD=0. Quy tắc ±3σ có ý nghĩa xác suất đặc biệt dưới phân phối chuẩn, không là quy tắc đúng cho mọi đuôi nặng. Winsorization cắt ngọn giá trị; không làm chỉ để “đạt kiểm định chuẩn” hoặc khiến kết quả đẹp.

Tích hợp gồm entity resolution, schema matching và giải quyết xung đột. “Price” và “Unit_Cost” có thể rất tương quan nhưng không cùng nghĩa. Cùng khách có địa chỉ khác có thể do thay đổi theo thời gian, không phải một trong hai sai. Chuẩn hóa đơn vị tiền tệ, thời gian và định nghĩa trước so sánh. Trong hệ dữ liệu có lịch sử, slowly changing dimension type 2 thêm phiên bản hiệu lực từ ngày nào, đến ngày nào, để fact nối đúng thời điểm.

## Biến đổi, mã hóa và rời rạc hóa

StandardScaler học $z=(x-\mu_{train})/\sigma_{train}$; MinMaxScaler học min/max trên tập huấn luyện và ánh xạ về khoảng, nhưng tập kiểm tra có thể vượt [0,1]. RobustScaler dùng median/IQR. Chuẩn hóa thang đo không khiến biến tuân theo phân phối chuẩn. Log1p giảm độ lệch phải cho biến không âm, nhưng không dùng được tùy tiện cho lợi nhuận âm; cần chọn phép đổi phù hợp miền.

One-hot cho nominal tránh thứ tự giả; integer encoding thích hợp khi thuật toán hiểu categorical hoặc biến thực có thứ tự được chấp nhận. Unknown category cần quy tắc; encoding bỏ mức mới không tự khắc phục thay đổi phân phối giữa các miền dữ liệu. Target encoding dùng nhãn để tính đặc trưng nên phải cross-fit trong tập huấn luyện; làm trên cả bảng trước split gây rò rỉ thông tin mạnh. Rời rạc hóa equal-width nhạy điểm ngoại lệ, equal-frequency có thể có biên trùng, supervised discretization phải tránh nhìn nhãn tập kiểm tra.

Các phép biến đổi được học trong từng vòng kiểm định chéo. Một bước “không dùng y” như PCA vẫn có thể rò rỉ thông tin nếu fit trên tập kiểm tra vì nó đã nhìn phân phối tập kiểm tra. Ngược lại, kiểm tra schema và quy tắc parse không học từ dữ liệu có thể áp trước split. Phân biệt rõ kiểm toán đầu vào với học tham số; pipeline giúp thực thi kỷ luật này [@sklearn].

## Lựa chọn đặc trưng, PCA và SVD

Phương pháp lọc (filter) chọn theo thống kê như phương sai, thông tin tương hỗ hoặc chi-square. Phương pháp bao (wrapper) tìm tập con bằng hiệu quả dự đoán của mô hình; phương pháp nhúng (embedded) lựa chọn ngay trong quá trình tối ưu, như Lasso tạo một số hệ số bằng 0. Phép chọn đặc trưng chi-square của thư viện thường yêu cầu giá trị không âm, không áp lên z-score âm rồi bỏ qua cảnh báo. Chọn tập con trên toàn dữ liệu trước khi CV cũng gây rò rỉ; bước chọn phải nằm trong từng vòng huấn luyện của CV.

PCA giải $\max_{\|v\|=1}v^TSv$. Lagrange cho $Sv=\lambda v$, nên hướng tối đa là vector riêng lớn nhất. Các hướng tiếp theo vuông góc với các hướng đã chọn và giữ lại nhiều phương sai nhất trong phần còn lại. Với dữ liệu centered, chiếu $Z=XV_k$, tái tạo $\hat X=ZV_k^T$, sai số bình phương nhỏ nhất trong các xấp xỉ hạng k. Chuẩn hóa trước PCA tùy mục tiêu: giữ phương sai theo đơn vị thật hoặc so biến trên cùng thang đo.

Ví dụ ba điểm (1,1),(2,2),(3,3), tâm=(2,2), hiệp phương sai=[[1,1],[1,1]]. Trị riêng 2 và 0, hướng chính $(1,1)/\sqrt2$. Tọa độ chiếu là $(-\sqrt2,0,\sqrt2)$, giữ một thành phần tái tạo chính xác. Hướng $(-1,-1)/\sqrt2$ cũng đúng với điểm chiếu đổi dấu. LAB-PCA kiểm tra trị riêng bằng cả SVD và sklearn trên wine.

TruncatedSVD thường dùng cho ma trận TF-IDF thưa mà không trừ trung bình, vì phép trừ này có thể biến phần lớn số 0 thành số khác 0. Mục tiêu do đó khác PCA trên dữ liệu đã tâm hóa. Lấy mẫu, tổng hợp, histogram, biến đổi wavelet và mô hình tham số là những cách giảm dữ liệu khác. Biến đổi Haar trên cặp (a,b) dùng trung bình/hiệu chuẩn hóa $(a+b)/\sqrt2,(a-b)/\sqrt2$; bỏ hệ số nhỏ tạo xấp xỉ có mất thông tin. Không phải mọi phép nén đều bảo toàn cấu trúc có ích cho khai phá.

## Quy trình tiền xử lý và ví dụ PCA đầy đủ

Một quy trình dữ liệu bảng có thể thực hiện như sau: xác định khóa, nhãn và thời điểm; kiểm tra định dạng cùng miền hợp lệ; chia tập theo thiết kế đánh giá; học quy tắc điền thiếu, mã hóa, chuẩn hóa và chọn đặc trưng trên tập huấn luyện; dùng đúng quy tắc đó để biến đổi tập còn lại; kiểm tra số hàng, tên cột và giá trị hữu hạn sau biến đổi. Khi CV, toàn bộ chuỗi học quy tắc phải được thực hiện lại trong từng vòng.

Ba nhóm giảm dữ liệu cần phân biệt: **giảm số chiều** bỏ hoặc kết hợp đặc trưng; **giảm số lượng biểu diễn** dùng lấy mẫu, mô hình hồi quy, histogram, cụm hoặc tổng hợp; **nén dữ liệu** thay cách biểu diễn, có thể có hoặc không mất mát. Chọn một mẫu phân tầng giữ nhóm hiếm có mục tiêu khác PCA giữ phương sai; không dùng tên “giảm dữ liệu” để bỏ qua khác biệt này.

Với PCA trên ba điểm $(1,1),(2,2),(3,3)$, thực hiện theo thứ tự:

1. Tâm hóa bằng $\bar x=(2,2)$, được $X_c=\begin{bmatrix}-1&-1\\0&0\\1&1\end{bmatrix}$.
2. Tính $S=X_c^TX_c/(3-1)=\begin{bmatrix}1&1\\1&1\end{bmatrix}$.
3. Giải $\det(S-\lambda I)=\lambda(\lambda-2)=0$, được hai trị riêng 2 và 0.
4. Chọn $v_1=(1,1)^T/\sqrt2$, rồi tính $z=X_cv_1=(-\sqrt2,0,\sqrt2)^T$.
5. Tái tạo từng điểm bằng $\hat x_i=\bar x+z_iv_1$. Điểm đầu trở lại (1,1), điểm giữa (2,2), điểm cuối (3,3).

Tỷ lệ phương sai giải thích của thành phần đầu là $2/(2+0)=1$. Ví dụ có hạng đúng bằng 1 nên không có sai số tái tạo; dữ liệu thực thường có nhiều trị riêng dương. Khi chọn số thành phần bằng tỷ lệ tích lũy, cần kiểm tra thêm hiệu quả của nhiệm vụ sau PCA trên dữ liệu thẩm định. Thông tin hữu ích cho nhãn có thể nằm ở một hướng phương sai nhỏ.

Với làm trơn theo bin, phải nêu cả cách chia bin và quy tắc thay giá trị. Chẳng hạn bin (2,4,9) có mean=5, median=4 và biên (2,9); làm trơn theo trung bình cho (5,5,5), theo trung vị cho (4,4,4), theo biên gần nhất cho (2,2,9). Đây là ba phép biến đổi khác nhau, đều có thể làm mất cấu trúc cục bộ.

## Các quy tắc biến đổi cần tính được và kiểm tra được

Min–max tổng quát đưa x về khoảng [a,b] bằng $x'=a+(x-m)(b-a)/(M-m)$, với m,M là min,max học từ train, M>m. Chuẩn hóa z-score dùng $x'=(x-\mu)/\sigma$, với $\sigma>0$. Chuẩn hóa theo dịch dấu thập phân dùng $x'=x/10^q$, chọn số nguyên q nhỏ nhất để trị tuyệt đối lớn nhất sau đổi nhỏ hơn 1. Ví dụ max trị tuyệt đối bằng 986 thì q=3; giá trị -98.6 trở thành -0.0986. Các phép này thay thang đo, không bảo đảm phân phối chuẩn.

MAD là median của $|x_i-\operatorname{median}(x)|$. Một quy ước robust z-score là $z_i^*=0.67449[x_i-\operatorname{median}(x)]/MAD$ khi MAD>0; hệ số 0.67449 gắn với phân phối chuẩn tham chiếu. Khi MAD=0 không tự chia cho một số rất nhỏ rồi coi cảnh báo là có ý nghĩa. Trong bài dự đoán, các ngưỡng học từ dữ liệu cần được ước lượng trên train.

Ví dụ IQR với dữ liệu đã sắp (1,2,3,4,5,6,7,20): dùng **trung vị của mỗi nửa mẫu** thì Q1=2.5, Q3=6.5, IQR=4; hàng rào là -3.5 và 12.5, nên 20 được gắn cờ. Nếu dùng nội suy phân vị tuyến tính kiểu mặc định của một số thư viện, Q1=2.75, Q3=6.25, IQR=3.5; hàng rào là -2.5 và 11.5. Hai cách đều gắn cờ 20 ở ví dụ này nhưng số ngưỡng khác nhau. Khi làm bài phải ghi quy ước; gắn cờ chưa quyết định xóa.

Chia khoảng đều cho miền [0,12] với ba bin có bề rộng 4. Có thể quy định [0,4), [4,8), [8,12] để không mất giá trị lớn nhất; điểm 4 thuộc bin thứ hai. Chia tần suất đều cố giữ số quan sát gần nhau nhưng các giá trị bằng nhau có thể làm số bin hoặc cỡ bin khác yêu cầu. Rời rạc hóa có giám sát có thể dùng entropy của nhãn ở các ngưỡng; ChiMerge bắt đầu từ các khoảng nhỏ rồi gộp các khoảng kề có phân bố lớp tương tự theo chi-bình phương. Ngưỡng chọn từ nhãn phải học trong train/CV.

Phân cấp khái niệm định danh có thể lấy từ schema hoặc tri thức miền như thành phố→tỉnh→quốc gia. Thứ tự số giá trị phân biệt là một gợi ý, không đủ chứng minh quan hệ phân cấp: nhiều mã bưu chính hơn tỉnh không tự cho biết mã nào thuộc tỉnh nào. Các phân cấp có thể có nhiều đường tổng quát hóa; cần quy tắc tránh đếm trùng.

Lấy mẫu ngẫu nhiên đơn cho mỗi đơn vị xác suất chọn như nhau theo thiết kế; lấy mẫu phân tầng phân bổ mẫu trong các nhóm đã xác định, có thể theo tỷ lệ hoặc cố ý tăng nhóm hiếm. Khi tăng nhóm hiếm để ước lượng toàn quần thể, cần trọng số phù hợp. Lấy mẫu theo cụm chọn nhóm đơn vị, khác lấy mẫu phân tầng. Nén lossless khôi phục đúng biểu diễn gốc; biến đổi Haar chỉ gây mất mát khi bỏ hoặc lượng tử hóa hệ số. Giữ toàn bộ hệ số Haar là một biến đổi khả nghịch, không mặc nhiên là nén có mất mát.

Trong giảm dữ liệu tham số, hồi quy biểu diễn quan hệ số bằng các hệ số; mô hình log-linear của bảng nhiều chiều biểu diễn log số đếm kỳ vọng qua các hiệu ứng và tương tác. Tên log-linear này khác mô hình hồi quy $\log y$ theo x. Histogram lưu số đếm theo bin, tổng hợp cube giữ độ đo theo nhóm, còn đại diện cụm cần kèm trọng số nếu dùng để xấp xỉ tổng thể. Mỗi cách làm mất các chi tiết khác nhau và phải được kiểm tra theo nhiệm vụ khai phá.

# Kho dữ liệu, cube và tổng quát hóa

**Ký hiệu trong chương.** d là số chiều phân tích, không phải số cột bất kỳ trong bảng; $l_j$ là số mức được chọn ở chiều j khi đếm cuboid, có tính mức ALL theo quy ước. Dấu * trong ví dụ cube biểu thị đã tổng hợp chiều đó. n là số đơn vị đúng grain đang đếm; SUM/COUNT phải tính trên cùng phạm vi. t-weight lấy mẫu số trong lớp mục tiêu, d-weight lấy mẫu số qua các lớp tại cùng mô tả.

## Kho dữ liệu và mô hình đa chiều

Kho dữ liệu (data warehouse) là kho tích hợp hướng chủ đề, có lịch sử và được tổ chức phục vụ phân tích. OLTP tối ưu giao dịch ngắn, cập nhật và tính toàn vẹn; OLAP tối ưu đọc, tổng hợp, nhiều chiều và lịch sử. ETL biến đổi trước khi nạp; ELT nạp trước rồi biến đổi trong nền lưu trữ/tính toán. ELT không chỉ dành cho data lake và ETL không tự bảo đảm sạch; đây là lựa chọn kiến trúc và quản trị.

Mô hình sao (star schema) có bảng sự kiện (fact) ở trung tâm và các bảng chiều (dimension) tương đối phẳng. Mô hình bông tuyết (snowflake) chuẩn hóa chiều thành nhiều bảng; chòm sao sự kiện (fact constellation) có nhiều bảng sự kiện chia sẻ các chiều. Mức chi tiết của một hàng (grain) phải được xác định trước các độ đo (measure): một dòng hóa đơn khác một đơn hàng; tồn kho theo ngày là đại lượng trạng thái, khác luồng bán hàng. Các chiều dùng chung định nghĩa (conformed dimensions) cho phép so chéo fact có cùng định nghĩa thời gian/sản phẩm.

Measure additive cộng được trên mọi chiều phù hợp, ví dụ số lượng dòng hàng; semi-additive như tồn kho không cộng theo thời gian; non-additive như distinct customer hoặc margin cần tính từ thành phần. AVG là algebraic vì giữ sum/số đếm; median là holistic trong thiết kế tổng hợp chính xác tổng quát. Average of averages chỉ đúng khi trọng số bằng nhau hoặc đã dùng trọng số.

Ví dụ cửa hàng A có hai đơn 100 và 200, B có một đơn 900. Trung bình chung=1200/3=400, không phải (150+900)/2=525. Một cuboid chỉ giữ AVG mà mất số đếm không thể roll-up chính xác khi nhóm khác cỡ. LAB-OLAP bảo toàn Sales qua ETL rồi truy vấn SQL theo year/region/category.

## Các thao tác OLAP và triển khai

Roll-up tăng cấp tổng hợp, ví dụ ngày→tháng→năm; drill-down làm ngược nếu giữ chi tiết; slice cố định một chiều; dice chọn một vùng nhiều điều kiện; pivot đổi cách trình bày trục. Drill-through mở bản ghi chi tiết từ ô tổng hợp khác drill-down theo hierarchy. Những thao tác này do người dùng chọn chiều/mức, trong khi khai phá tìm mẫu tự động có thể chạy trên cube hoặc bảng.

ROLAP dùng quan hệ và SQL, MOLAP lưu cấu trúc đa chiều, HOLAP kết hợp. Materialize full cube giảm độ trễ truy vấn nhưng tăng lưu trữ/cập nhật; partial materialization chọn cuboid theo workload; no materialization tính khi cần. Bitmap index phù hợp một số cột số giá trị phân biệt thấp và tác vụ đọc, nhưng chi phí cập nhật và đặc điểm engine ảnh hưởng lựa chọn. Không thể suy kết luận hiệu năng chỉ từ tên kiến trúc.

Với d chiều, lattice có $2^d$ tập chiều, nhưng tổng số ô thực phụ thuộc số giá trị phân biệt, mức độ thưa và số dòng. Full cube 10 chiều có 1024 cuboid, không có nghĩa chỉ 1024 ô. Iceberg cube chỉ giữ ô vượt ngưỡng aggregate. Khi aggregate là số đếm không âm, nếu một ô chi tiết đủ điều kiện thì ô tổng quát cha cũng đủ; số đếm của ô con không vượt cha, nhờ đó có thể prune. Với SUM có số âm, tính phản đơn điệu mong muốn có thể không giữ.

## BUC, MultiWay, Star-Cubing và query nâng cao

MultiWay aggregation chia mảng thành chunk và phối hợp tính nhiều chiều để tái sử dụng kết quả; hữu ích khi cấu trúc mảng/độ đặc phù hợp. BUC duyệt phân hoạch top-down trên tập chiều, chia theo giá trị, kiểm tra ngưỡng rồi đệ quy; hữu ích cho iceberg thưa. Star-Cubing kết hợp chia sẻ cây, star reduction và aggregation nhằm giảm trùng tính. Đây là các chiến lược thực thi, không phải chỉ các vòng groupby có tên khác [@han, ch. 5].

Minh họa BUC: ba dòng (N,A),(N,A),(S,B), minsup=2. Ô N count2 được mở rộng và giữ (N,A) count2; nhánh S count1 bị prune. Apex count3 và các tổng theo Category phải được xét trong quá trình duyệt đầy đủ, không bị mất chỉ vì duyệt Region trước. Một demo chỉ lọc groupby full detail không tạo đủ iceberg cube các tập chiều.

Shell fragments tiền tính trên các nhóm ít chiều để trả truy vấn subspace, tránh full cube. Lấy mẫu cube ước lượng aggregate kèm bất định, không chính xác như full scan. Discovery-driven analysis dùng độ lệch khỏi kỳ vọng theo nhiều đường drill-down; phần dư lớn gợi nơi cần xem, không tự là bằng chứng sai phạm. Ranking cube hỗ trợ top-k theo measure; tiêu chuẩn tie và workload phải rõ.

## Attribute-oriented induction và so sánh lớp

Concept hierarchy tổng quát hóa city→region→country hoặc age→age band. AOI bỏ thuộc tính không thể tổng quát hữu ích, nâng mức thuộc tính nhiều giá trị, gộp các tuple giống sau tổng quát và tích lũy trọng số. Ngưỡng số giá trị và số dòng kiểm soát độ gọn nhưng phải cân bằng khả năng diễn giải. Quy tắc mức cao có thể che nhóm nhỏ khác biệt.

Đặc trưng hóa mô tả một lớp mục tiêu; discrimination so lớp mục tiêu với lớp đối chiếu bằng cùng cấp khái niệm và mẫu số. Ví dụ 60% nhóm Consumer ở vùng West không có nghĩa 60% khách West là Consumer: hai xác suất có điều kiện đảo chiều. LAB-AOI tính within-segment share bằng `transform('sum')` để mẫu số khớp câu hỏi. Cần ghi đang đếm dòng, khách hay doanh thu.

## Kiến trúc ba tầng và triển khai kho dữ liệu

Kho dữ liệu có bốn đặc trưng kinh điển: hướng chủ đề, tích hợp, biến thiên theo thời gian và ít thay đổi theo giao dịch trực tiếp. “Ít thay đổi” có nghĩa dữ liệu được khai thác chủ yếu để đọc và phân tích; kho vẫn có quá trình nạp, sửa sai và quản lý phiên bản. Kiến trúc ba tầng gồm tầng dưới thu nhận/lưu trữ dữ liệu cùng metadata, tầng giữa phục vụ OLAP, tầng trên cung cấp truy vấn, báo cáo, trực quan và khai phá. Metadata mô tả nguồn, định nghĩa, đơn vị, khóa và lịch nạp; thiếu chúng dễ khiến các phòng ban dùng cùng tên nhưng khác nghĩa.

Mô hình sao bán lẻ có fact dòng hàng với khóa ngày, sản phẩm, cửa hàng và các measure số lượng, doanh thu, chi phí. Các bảng chiều mô tả ngày, sản phẩm và cửa hàng. Nếu fact ở mức dòng hàng, số đơn phải đếm riêng mã đơn; cộng một cột “số đơn=1” trên mỗi dòng sẽ đếm thừa đơn nhiều mặt hàng. Thiết kế từ trên xuống ưu tiên mô hình toàn tổ chức; từ dưới lên phát triển các data mart dùng chiều tương thích; cách kết hợp cần duy trì định nghĩa chung.

## Ví dụ cube: không bỏ sót các mức tổng hợp

Xét ba dòng (Vùng Bắc, A), (Vùng Bắc, A), (Vùng Nam, B). Với hai chiều và measure COUNT, có bốn cuboid; dấu * chỉ mức tổng hợp mọi giá trị, không phải một giá trị thật trong dữ liệu.

|Cuboid|Các ô có số đếm dương|Giữ lại khi ngưỡng đếm bằng 2|
|---|---|---|
|Không chiều|(*,*)=3|(*,*)=3|
|Vùng|(Bắc,*)=2; (Nam,*)=1|(Bắc,*)=2|
|Sản phẩm|(*,A)=2; (*,B)=1|(*,A)=2|
|Vùng, sản phẩm|(Bắc,A)=2; (Nam,B)=1|(Bắc,A)=2|

BUC có thể tỉa nhánh Vùng Nam khi count=1, nhưng vẫn phải tạo kết quả (*,A) ở một nhánh tổng hợp thích hợp. Chỉ lọc bảng nhóm hai chiều sẽ thiếu ba cuboid còn lại. Với nhiều mức trong từng chiều, số cuboid không còn chỉ là $2^d$; nếu chiều j có $l_j$ mức lựa chọn, số kết hợp mức là $\prod_j l_j$ khi tính cả mức ALL trong $l_j$.

## Ví dụ AOI: trọng số đặc trưng hóa và so sánh lớp

Sau khi tổng quát hóa thành vùng, lớp khách quay lại có 30 khách Bắc và 20 khách Nam; lớp không quay lại có 10 khách Bắc và 40 khách Nam. Trọng số đặc trưng hóa (t-weight) của Bắc trong lớp quay lại là $30/(30+20)=60\%$. Trọng số phân biệt (d-weight) của lớp quay lại trong vùng Bắc là $30/(30+10)=75\%$. Đại lượng thứ nhất mô tả cơ cấu trong lớp; đại lượng thứ hai so các lớp tại cùng mô tả. Đổi mẫu số là đổi câu hỏi.

AOI giữ một bộ đếm khi gộp các tuple đã tổng quát, nhờ đó tổng trọng số không đổi. Phân cấp khái niệm, ngưỡng số giá trị thuộc tính và ngưỡng số tuple quyết định độ khái quát. Khi phân tích mức liên quan của thuộc tính để mô tả lớp, có thể so entropy trước và sau chia theo thuộc tính; thuộc tính làm giảm entropy lớn hơn mang nhiều thông tin phân biệt hơn theo tiêu chí đó.

## Thiết kế logic, vật lý và quá trình nạp kho

Thiết kế kho bắt đầu từ quy trình kinh doanh và quyết định cần hỗ trợ. Tiếp đó xác định mức chi tiết một hàng, các chiều và các độ đo; kiểm tra khả năng tổng hợp theo từng chiều trước khi chọn bảng sao hay bông tuyết. Có thể nhìn bài toán từ bốn phía: nhu cầu quản lý, dữ liệu nguồn, cấu trúc kho và câu hỏi phân tích. Một hệ mô tả tốt quan hệ bảng nhưng không trả đúng câu hỏi nghiệp vụ vẫn chưa đạt yêu cầu thiết kế.

**Thiết kế logic** xác định bảng, khóa, quan hệ, mức chi tiết và các chiều tương thích. **Thiết kế vật lý** chọn lưu trữ, phân vùng, chỉ mục và các bảng tổng hợp vật hóa theo khối lượng truy vấn. **Thiết kế ETL** xác định cách trích xuất, kiểm tra, đổi mã/đơn vị, quản lý khóa thay thế, nạp tăng dần, xử lý dòng đến muộn và đối soát. Khu vực staging tách dữ liệu nguồn tạm khỏi dữ liệu đã được chuẩn hóa trong kho; EDW phục vụ toàn doanh nghiệp, data mart tập trung theo chủ đề/bộ phận, virtual warehouse chủ yếu cung cấp các view trên dữ liệu nguồn với mức vật hóa được chọn.

Nạp kho cần có khả năng chạy lại mà không nhân đôi dữ liệu, nhận diện lần nạp và kiểm tra số dòng/tổng measure. Dữ liệu đã nạp vẫn có thể được sửa theo quy trình kiểm soát hoặc bổ sung phiên bản lịch sử. Tính nonvolatile nói về việc không để các giao dịch vận hành thông thường tùy tiện cập nhật kho, không phải cấm tuyệt đối mọi sửa/xóa dữ liệu.

Bitmap index biểu diễn mỗi giá trị bằng dãy bit đánh dấu các dòng phù hợp; kết hợp điều kiện bằng phép AND/OR trên bit giúp lọc một số truy vấn phân tích. Join index lưu thông tin liên hệ giữa các dòng/bảng để giảm lặp phép nối. Phân vùng theo thời gian có thể bỏ qua vùng không liên quan; vật hóa một cuboid phù hợp có thể tránh tổng hợp lại chi tiết. Hiệu quả phụ thuộc engine, số giá trị phân biệt, độ thưa, cập nhật và workload; không thể bảo đảm mô hình sao luôn nhanh hơn mô hình bông tuyết ở mọi hệ thống.

## Phân biệt hai cách phân loại measure và các cube mở rộng

Tính cộng được hỏi có thể cộng qua **chiều nào**: additive, semi-additive, non-additive. Phân loại tính toán hỏi cần giữ **thông tin nào** để tổng hợp: distributive như SUM/COUNT/MIN/MAX có thể kết hợp kết quả từng phần bằng phép cùng loại; algebraic như AVG cần một số hữu hạn thành phần SUM và COUNT; holistic như median chính xác nói chung không thể khôi phục từ một bản tóm tắt có kích thước cố định độc lập số quan sát. Hai hệ phân loại không thay thế nhau.

Base cuboid là mức chi tiết nhất, apex là tổng hợp toàn bộ. Khi mỗi chiều chỉ có mức chi tiết và ALL, lattice có $2^d$ cuboid; nếu có nhiều cấp thì dùng tích số mức. Closed cube lưu các ô đại diện không thể chuyên biệt hóa thêm mà vẫn giữ cùng độ đo theo định nghĩa đóng đang dùng; nó không đồng nghĩa iceberg cube lọc theo ngưỡng. Cube shell chỉ vật hóa các cuboid có số chiều giới hạn, còn shell fragment tiền tính các nhóm chiều để ghép trả lời truy vấn nhiều chiều.

Prediction cube lưu cấu trúc phục vụ dự đoán theo các lát/cấp dữ liệu; multifeature cube hỗ trợ nhiều phép tổng hợp có liên hệ ở các mức chi tiết khác nhau. Khi khám phá ngoại lệ trong cube, SelfExp đánh giá ô đang nhìn, InExp tóm tắt mức ngoại lệ ở các ô chi tiết bên dưới, PathExp gợi đường đi sâu theo một chiều. Chúng dựa vào sai lệch so mô hình kỳ vọng và độ chuẩn hóa, không chỉ so số tuyệt đối lớn nhất. Starnet biểu diễn các chiều và các cấp phân cấp quanh một điểm trung tâm để người dùng xác định đường tổng hợp/truy vấn; nó là mô hình truy vấn, không phải thêm một loại schema lưu trữ.

Để triển khai AOI hiệu quả, dùng bảng ánh xạ giá trị→mức khái niệm, tổng quát rồi gộp các tuple trùng bằng số đếm, chỉ nâng mức thuộc tính vi phạm ngưỡng. Khi đã bỏ mức chi tiết và không giữ dữ liệu gốc hoặc cube tương ứng, không thể drill-down để tái tạo chính xác chi tiết đã mất. Phân tích thuộc tính liên quan có thể dùng information gain để ưu tiên các thuộc tính phân biệt lớp, nhưng ngưỡng và mức khái niệm phải nhất quán giữa lớp mục tiêu và lớp đối chiếu.

# Tập mục thường xuyên, luật kết hợp và mẫu nâng cao

**Ký hiệu trong chương.** Một giao dịch t là tập item; n là số giao dịch, X/A/B/L là các tập mục theo mục đang xét. $s(X)$ là tỷ lệ giao dịch chứa X; số đếm bằng $n\,s(X)$. AB viết ngắn cho $A\cup B$, không phải nhân hai số. $C_k,L_k$ lần lượt là tập ứng viên và tập thường xuyên có k mục; T(X) là tập mã giao dịch chứa X. Vế trái/vế phải luật không giao nhau, đều không rỗng; ngưỡng support tương đối khác ngưỡng đếm tuyệt đối.

## Định nghĩa và các phép đo

Với cơ sở n giao dịch, support của itemset X là $s(X)=|\{t:X\subseteq t\}|/n$. Luật $A\to B$ yêu cầu A và B không giao nhau, cả hai đều không rỗng. Support luật là $s(A\cup B)$, confidence=$s(A\cup B)/s(A)$, lift=$s(A\cup B)/[s(A)s(B)]$. Confidence có hướng; lift đối xứng với việc đổi A và B trong cặp cố định. Luật không diễn đạt thứ tự mua hoặc quan hệ nhân quả.

Leverage=$s(A\cup B)-s(A)s(B)$ biểu thị chênh tỷ lệ so độc lập. Conviction=$(1-s(B))/(1-conf)$ khi mẫu số dương; trường hợp confidence=1 có giới hạn vô hạn hoặc suy biến cần xem s(B). Kulczynski là trung bình của hai độ tin cậy có điều kiện; cosine tập mục là $s(AB)/\sqrt{s(A)s(B)}$. Chọn phép đo phải xét null transactions và mất cân bằng tỷ lệ nền.

Với 5 giỏ ABC,AB,AC,BC,ABC: số đếm A=B=C=4, số đếm AB=AC=BC=3, số đếm ABC=2. Luật A→B có support 0.6, confidence 0.75, lift 0.9375 và leverage -0.04. B phổ biến 80%, nên biết A không cải thiện cơ hội gặp B. Đây là phản ví dụ cho quan niệm “confidence cao là liên hệ dương”. LAB-APR tính và kiểm tra bằng code.

## Apriori: sinh và tỉa ứng viên

Nếu X phổ biến, mọi tập con của X phổ biến; tương đương nếu X không phổ biến thì mọi tập chứa X không phổ biến. Chứng minh: mọi giao dịch chứa Y⊇X cũng chứa X, nên số đếm(Y)≤số đếm(X). Thuộc tính phản đơn điệu này cho phép tỉa, không cần giả định các mặt hàng xuất hiện độc lập.

Thuật toán: đếm singleton để có L1; join các tập trong L(k-1) tạo ứng viên k mục; prune ứng viên nếu một tập con k-1 không thuộc L(k-1); scan giao dịch để đếm; giữ ứng viên đủ ngưỡng; lặp đến khi level rỗng. Với min_count=2 trong ví dụ, L1 có 3 tập, L2 có 3 và L3 có 1. Nếu min_count=4, L2 rỗng nên không tạo ABC. Min_support thực số phải đổi ngưỡng theo ceil(n*s), lưu ý sai số số thực quanh ranh giới.

Không có một complexity thấp áp cho mọi dữ liệu: số tập mục thường xuyên có thể mũ theo số item, vì chính output lớn. Apriori tốn nhiều lượt scan và ứng viên; hash tree, partitioning, lấy mẫu và transaction reduction giảm một số chi phí trong các bối cảnh cụ thể. Không báo O(n) chỉ vì một vòng đếm singleton là tuyến tính.

## FP-growth: nén tiền tố và cây điều kiện

FP-tree loại item không phổ biến, sắp item trong mỗi giỏ theo thứ tự support toàn cục và chèn đường đi với số đếm. Các giỏ có tiền tố chung chia sẻ nút, nhưng cùng item ở nhánh khác là nút khác. Header table liên kết các nút cùng item để lấy cơ sở mẫu có điều kiện. Khai phá từng hậu tố từ item ít phổ biến, dựng cây điều kiện có trọng số và đệ quy, không sinh ứng viên level như Apriori [@mlxtend].

Trong ví dụ ABC,AB,AC,BC,ABC với tie-break A<B<C, hai giỏ ABC chung đường A→B→C. Đếm root child A là 4, child B dưới A là 3, C dưới AB là 2; nhánh A→C có count1 và root→B→C có count1. Conditional base của C gồm AB:2, A:1, B:1. Số đếm A trong base=3, B=3, AB=2; từ đó khôi phục AC,BC,ABC. Không cộng số đếm của tổ tiên thay trọng số của nút C, vì sẽ đếm quá mức.

LAB-FP tự cài header theo danh sách nút và đệ quy cây. Nó đối chiếu mọi tập phổ biến và số đếm với Apriori ở năm ngưỡng; không chỉ so số lượng pattern. Trên bakery, LAB-BASKET so cả hai thư viện và kiểm tra một số luật bằng đếm trực tiếp. Thời gian nhỏ trên bản dữ liệu cố định 298 giỏ không chứng minh FP-growth luôn nhanh hơn.

## Tập đóng, tập tối đại, Eclat và khai phá có ràng buộc

Tập mục đóng (closed itemset) không có tập chứa thực sự nào có cùng support. Tập thường xuyên tối đại (maximal frequent itemset) không có tập chứa thực sự nào còn thường xuyên. Các tập tối đại tạo biểu diễn gọn hơn nhưng làm mất support của tập con; các tập đóng giữ đủ thông tin để khôi phục support của tập con thường xuyên qua phép đóng. Trong ví dụ năm giỏ với ngưỡng đếm 2, ABC là tối đại; các tập đơn và cặp cũng đóng vì số đếm của chúng khác mọi tập chứa. Không dùng riêng các tập tối đại thay bảng support đầy đủ khi cần tính mọi confidence.

Eclat dùng biểu diễn dọc: mỗi tập mục X gắn với tập mã giao dịch T(X) chứa nó, với $T(X\cup Y)=T(X)\cap T(Y)$. Số đếm của hợp hai tập mục bằng số phần tử trong giao hai tập mã giao dịch. Ví dụ T(A)={1,2,3,5}, T(B)={1,2,4,5}, nên T(AB)={1,2,5} và số đếm AB bằng 3. Cách này thay việc quét lại các giỏ bằng phép giao tập; hiệu quả phụ thuộc mật độ, cách nén và độ dài danh sách. Diffset lưu phần chênh giữa các tập mã giao dịch để tiết kiệm bộ nhớ trong một số trường hợp.

Ràng buộc đơn điệu như “chứa ít nhất một mặt hàng sữa” khi đã đúng thì mọi tập chứa vẫn đúng. Ràng buộc phản đơn điệu như “tổng giá không vượt ngân sách”, với giá từng mặt hàng không âm, cho phép tỉa mọi tập chứa khi đã vượt ngân sách. Ràng buộc có thể kiểm tra trực tiếp trên từng mục (succinct constraint) cho phép lọc sớm; ràng buộc chuyển đổi (convertible constraint) có tính đơn điệu thích hợp sau khi sắp mục theo một thứ tự phù hợp. Không phải mọi điều kiện đều lọc sớm được: “giá trung bình ít nhất bằng a” không phản đơn điệu tổng quát vì thêm một mặt hàng đắt có thể làm một tập đang không đạt trở thành đạt.

Khai phá đa mức dùng phân cấp khái niệm, có thể đặt ngưỡng support khác nhau theo cấp sản phẩm. Luật đa chiều kết hợp các thuộc tính như nhóm tuổi và loại hàng; nếu dùng để dự đoán, quy tắc rời rạc hóa phải học trong train. Các mẫu rất dài có thể gây bùng nổ ứng viên; kỹ thuật hợp nhất mẫu, khai phá xấp xỉ hoặc nén đánh đổi mục tiêu và độ đầy đủ. Khi khảo sát hàng triệu luật, cần lọc theo câu hỏi, loại luật dư thừa và kiểm chứng trên dữ liệu riêng để hạn chế kết luận tình cờ.

## Ví dụ từng bước: Apriori và FP-growth

Cho T1=ABC, T2=AB, T3=AC, T4=BC, T5=ABC. Quy định mỗi mặt hàng chỉ được tính một lần trong một giao dịch và min_support=0.6, nên ngưỡng đếm là $\lceil5\times0.6\rceil=3$. Trước hết đếm các tập một mục, sau đó nối các tập phổ biến để tạo ứng viên hai mục, rồi mới xét ba mục.

|Mức|Ứng viên và số đếm|Tập thường xuyên giữ lại|
|---|---|---|
|1|A:4; B:4; C:4|A, B, C|
|2|AB:3; AC:3; BC:3|AB, AC, BC|
|3|ABC:2|Không có|

Ứng viên ABC vượt qua bước tỉa tập con vì cả ba tập hai mục đều phổ biến, nhưng bị loại ở bước đếm. Nếu một tập con hai mục đã không phổ biến thì phải loại ABC trước khi quét dữ liệu. Vì $L_3$ rỗng, thuật toán dừng. Từ AB, sinh hai luật A→B và B→A; ở dữ liệu đối xứng này chúng có cùng confidence 3/4, còn nói chung không bằng nhau.

Với FP-growth, thống nhất thứ tự A trước B trước C khi bằng tần số. Cây sau khi chèn năm giao dịch là:

```text
root
  A:4
    B:3
      C:2
    C:1
  B:1
    C:1
```

Các đường tiền tố dẫn tới C tạo cơ sở điều kiện AB:2, A:1, B:1. Với ngưỡng đếm 3, A và B trong cơ sở đều đủ ngưỡng; cặp AB chỉ có đếm 2. Vì vậy khai phá theo hậu tố C cho AC và BC, không cho ABC. Dù cây điều kiện dùng dữ liệu có trọng số, support cuối cùng của AC vẫn chia cho năm giao dịch gốc, được 3/5.

Để thấy sự khác nhau giữa closed và maximal rõ hơn, xét dữ liệu khác: AB, AB, A với ngưỡng đếm 2. A có đếm 3 và AB có đếm 2 nên cả A, AB đều closed; B có cùng đếm 2 với tập chứa AB nên không closed. Chỉ AB maximal. Biết riêng maximal AB không suy được A có đếm 3; biết closed A và AB giữ được thông tin đó. Closure của B là AB.

Khi sinh luật từ một tập thường xuyên L, với mỗi vế phải H không rỗng và khác L, kiểm tra $s(L)/s(L\setminus H)\geq\text{minconf}$. Khi cùng giữ L và mở rộng H, confidence không tăng; có thể dùng tính chất này để tỉa việc sinh vế phải. Ngưỡng support kiểm soát độ phổ biến của tập, còn minconf kiểm soát luật có hướng; không thay thế hai ngưỡng cho nhau.

Nếu thêm 100 giỏ rỗng vào ví dụ năm giỏ, số đếm A, B, AB không đổi. Confidence A→B vẫn bằng 3/4, nhưng support AB thành 3/105 và lift thành $(3/4)/(4/105)=19.6875$. Do đó confidence bất biến khi thêm các giao dịch không chứa item nào đang xét, còn lift thì không. Tính nhạy với các giao dịch này cần được cân nhắc khi so luật giữa các cơ sở dữ liệu có cơ cấu giỏ khác nhau. Một luật đạt ngưỡng trên tập khai phá vẫn nên được kiểm tra độ ổn định ở thời kỳ hoặc tập dữ liệu khác.

## Mẫu hiếm, mẫu âm và các phép đo bổ sung trong giáo trình

Mẫu hiếm có support thấp theo ngưỡng đang xét nhưng vẫn có thể quan trọng, chẳng hạn tổ hợp lỗi ít gặp. Giảm ngưỡng chung để tìm tất cả mẫu hiếm thường gây bùng nổ đầu ra; có thể dùng ngưỡng theo item hoặc ràng buộc miền. Mẫu liên hệ âm theo lift có $s(AB)<s(A)s(B)$, khác một luật chứa phủ định như A→không B. Sự vắng mặt phải được định nghĩa trên cùng cơ sở giao dịch và khung mặt hàng; không thấy bản ghi chưa chắc là không có sự kiện.

Nếu A,B là hai tập mục và “không B” nghĩa là giao dịch không chứa đủ tập B, xác suất thực nghiệm của sự kiện chứa A nhưng không B bằng $P(A,\neg B)=s(A)-s(A\cup B)$. Do đó confidence của A→không B bằng $1-\operatorname{conf}(A\to B)$. Trong ví dụ năm giỏ, số giỏ có A nhưng không B là một, nên support luật này bằng 1/5 và confidence bằng 1/4. Không suy rằng luật phủ định có ích chỉ từ việc B vốn rất hiếm.

Với $c_{AB}=s(AB)/s(A)$ và $c_{BA}=s(AB)/s(B)$, all-confidence bằng $\min(c_{AB},c_{BA})$, max-confidence bằng $\max(c_{AB},c_{BA})$, Kulczynski bằng trung bình hai đại lượng, còn cosine bằng $\sqrt{c_{AB}c_{BA}}$. Trong ví dụ cả hai confidence đều 0.75 nên bốn phép đo cùng bằng 0.75. Nếu hai chiều mất cân bằng, chúng có thể khác mạnh. Các phép đo này bất biến khi thêm giao dịch không chứa A hay B; lift và chi-bình phương nhìn chung không có tính bất biến đó.

Imbalance ratio cho hai tập mục được viết
$$IR(A,B)=\frac{|s(A)-s(B)|}{s(A)+s(B)-s(AB)},$$
khi mẫu số dương. IR gần 0 thể hiện tần suất hai vế gần nhau; IR lớn cho thấy hai xác suất có điều kiện có thể rất khác. Không chọn một phép đo chỉ vì giá trị số lớn; cần hiểu nó phản ứng với tỷ lệ nền và mẫu số ra sao.

## Tối ưu tìm mẫu và phân biệt các hướng khai phá nâng cao

Apriori có thể giảm chi phí bằng bảng băm ứng viên, bỏ giao dịch không còn đóng góp cho mức sau, chia dữ liệu thành các phần, lấy mẫu có kiểm chứng hoặc đếm động. Với partitioning ở cùng ngưỡng support tương đối, mọi tập thường xuyên toàn cục phải thường xuyên trong ít nhất một phần; hợp ứng viên từ các phần rồi quét toàn bộ để xác nhận. Lấy mẫu chỉ cho kết quả gần đúng nếu không có bước kiểm tra hoặc điều kiện bảo đảm bổ sung.

Một metarule quy định hình dạng luật, chẳng hạn vế trái chứa nhóm tuổi và loại nghề, vế phải là loại sản phẩm. Ràng buộc dữ liệu xác định tập bản ghi; ràng buộc chiều/cấp xác định mức trừu tượng; ràng buộc độ thú vị đặt ngưỡng support/confidence hoặc tiêu chí khác. Tỉa không gian mẫu loại các ứng viên không thể đạt, còn tỉa không gian dữ liệu bỏ bản ghi/item không còn góp cho truy vấn. Đẩy ràng buộc vào sớm phải giữ tính đúng đắn của kết quả.

Luật định lượng có thể tạo khoảng trên biến số hoặc so thống kê có điều kiện của một nhóm; lựa chọn biên phải được kiểm tra độ ổn định. Khai phá đa mức có thể cho mẫu “đồ uống→bánh” phổ biến nhưng các cặp sản phẩm cụ thể hiếm hơn; support giữa các cấp không nên dùng lẫn. Pattern-fusion ghép các mẫu lõi để tìm các mẫu rất dài mà không liệt kê hết mọi tập con. Khai phá xấp xỉ/nén phải công bố loại thông tin bị mất; top-k có xét dư thừa cố giữ các mẫu bổ sung thông tin cho nhau, không chỉ lấy k dòng có support lớn nhất. Chú giải ngữ nghĩa mẫu nối mẫu với đối tượng/ngữ cảnh để diễn giải và tìm kiếm; đây là bước sử dụng tri thức miền sau hoặc trong khai phá.

# Phân loại: cây, Bayes và hệ luật

**Ký hiệu trong chương.** D là tập mẫu ở một nút cây, $D_v$ là phần tới nhánh v; $p_c$ là tỷ lệ lớp c tại nút. Trong Bayes, c là một nhãn lớp, $N_c$ là số mẫu lớp đó, $N_{jc}$ là số mẫu có đặc trưng j hiện diện trong lớp c; $\alpha>0$ là hệ số làm trơn theo công thức đang dùng. $Pa_j$ là tập biến cha của biến j trong DAG; CPT là bảng xác suất điều kiện theo các cấu hình biến cha. Ký hiệu lớp c không liên quan mật độ copula c ở Chương 3.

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

## Ví dụ chọn phép chia cây có trọng số

Một nút có tám mẫu gồm bốn dương, bốn âm nên entropy=1 và Gini=0.5. Phép chia A tạo hai nút: trái có ba dương, một âm; phải có một dương, ba âm. Mỗi nút con có Gini=0.375, entropy≈0.811278. Do hai nút đều có bốn mẫu, Gini sau chia bằng 0.375, mức giảm Gini=0.125, information gain≈0.188722 bit.

Phép chia B tạo một nút thuần hai dương và một nút sáu mẫu gồm hai dương, bốn âm. Gini nút thứ hai là $1-(2/6)^2-(4/6)^2=4/9$. Gini có trọng số sau chia là $(2/8)0+(6/8)(4/9)=1/3$, nên mức giảm bằng 1/6≈0.166667. Theo Gini, B tốt hơn A. Không lấy trung bình không trọng số hai nút con: kích thước hai nút khác nhau.

Nếu thuộc tính tạo nhiều nhánh, split information là $-\sum_v(n_v/n)\log_2(n_v/n)$. Gain ratio bằng information gain chia split information. Nó đánh giá thông tin về lớp trên mỗi đơn vị thông tin của phép phân chia; cần xử lý các trường hợp chia quá lệch và quy tắc lựa chọn đi kèm C4.5.

|Họ cây|Tiêu chí và kiểu chia điển hình|Điểm cần phân biệt|
|---|---|---|
|ID3|Information gain; chia nhiều nhánh theo mức của thuộc tính phân loại|Bản kinh điển cần mở rộng để xử lý đầy đủ biến liên tục, thiếu và pruning|
|C4.5|Gain ratio với quy tắc chọn đi kèm; ngưỡng cho biến liên tục|Có xử lý thiếu và cắt tỉa theo ước lượng lỗi; không chỉ thay tên gain|
|CART|Chia nhị phân; Gini cho phân loại, sai số bình phương cho hồi quy|Có cost-complexity pruning; khả năng nhận categorical/thiếu phụ thuộc phần mềm|

## Ví dụ Naive Bayes: cả xuất hiện lẫn vắng mặt

Có sáu tin học tập: ba spam và ba ham. Hai đặc trưng nhị phân cho biết có từ “free” và có từ “meeting”. Trong ba spam, số lần hiện diện là (2,0); trong ba ham là (0,2). Với Laplace $\alpha=1$, xác suất từng đặc trưng hiện diện trong spam là (3/5,1/5), trong ham là (1/5,3/5). Tiên nghiệm hai lớp đều bằng 1/2.

Tin mới có vector (1,0). Theo BernoulliNB, điểm chưa chuẩn hóa cho spam là $(1/2)(3/5)(1-1/5)=0.24$, cho ham là $(1/2)(1/5)(1-3/5)=0.04$. Chuẩn hóa được $P(\text{spam}\mid x)=0.24/(0.24+0.04)=6/7$. Mô hình chọn spam. Việc không có từ “meeting” đóng góp thừa số $1-\theta$; bỏ thừa số này sẽ đổi mô hình.

Nếu dùng GaussianNB cho một đặc trưng liên tục, thay xác suất bit bằng mật độ $f(x\mid c)=(2\pi\sigma_c^2)^{-1/2}\exp[-(x-\mu_c)^2/(2\sigma_c^2)]$. Mật độ tại một điểm có thể lớn hơn 1; xác suất trên một khoảng mới được tính bằng tích phân. Trường hợp phương sai lớp bằng 0 cần làm trơn theo quy tắc của bộ giải.

Trong mạng Bayes dạng C→X và C→Y, giả sử $P(C=1)=0.4$, $P(X=1\mid C=1)=0.75$, $P(Y=1\mid C=1)=0.5$; khi C=0, hai xác suất sau là 0.25 và 0.2. Theo phân rã đã giả định, $P(X=1,Y=1)=0.4(0.75)(0.5)+0.6(0.25)(0.2)=0.18$. Khi quan sát X=Y=1, hậu nghiệm C=1 bằng 0.15/0.18=5/6. Việc cộng qua hai giá trị C là loại biến ẩn bằng định luật xác suất toàn phần.

## Cách sử dụng luật phân loại

Một bộ luật có thể gồm: nếu có “free” và không “meeting” thì spam; nếu có “meeting” thì ham; mặc định ham. Nếu hai luật cùng khớp nhưng trái nhãn, phải biết bộ phân loại dùng luật đầu tiên, bỏ phiếu hay trọng số. CBA xây bộ phân loại từ luật kết hợp có nhãn ở vế phải; CMAR phối hợp nhiều luật và đánh giá liên hệ; CPAR kết hợp tìm kiếm kiểu tham lam với ý tưởng sinh nhiều luật dự đoán. Chỉ sinh các luật đủ support/confidence chưa hoàn tất quá trình tạo bộ phân loại.

## Đọc ký hiệu ở nút cây và tính gain ratio

Trong ký hiệu của slide, D là tập mẫu tại nút, $C_j$ là lớp thứ j và $p_j=|D\cap C_j|/|D|$. Phép thử thuộc tính A chia D thành các tập $D_v$. Entropy sau chia là $\operatorname{Info}_A(D)=\sum_v(|D_v|/|D|)H(D_v)$; gain bằng $H(D)-\operatorname{Info}_A(D)$. Trọng số là tỷ lệ mẫu tới từng nhánh, không phải tỷ lệ số nhánh. Gini dùng cùng phép lấy trung bình có trọng số nhưng thay entropy bằng $1-\sum_jp_j^2$.

Trong ví dụ phép chia B ở mục trước, hai nhánh có cỡ 2 và 6 trên tổng 8, nên split information bằng $H(1/4,3/4)\approx0.811278$. Entropy sau chia là $(1/4)0+(3/4)H(1/3,2/3)\approx0.688722$, gain≈0.311278 và gain ratio≈0.383689. Chỉ thay mẫu số số nhánh hoặc chia gain cho entropy lớp cha đều sai định nghĩa.

Với thuộc tính liên tục, có thể sắp các giá trị khác nhau, xét các ngưỡng giữa hai giá trị kế tiếp, tính tiêu chí có trọng số và chọn ngưỡng tốt nhất theo thuật toán. Ví dụ các giá trị 1,2,4 cho các ngưỡng ứng viên 1.5 và 3. Cây nhị phân có thể dùng lại cùng thuộc tính ở nút sau với ngưỡng khác; “không còn thuộc tính để chia” không có nghĩa mọi thuộc tính liên tục đã được dùng một lần thì bắt buộc dừng.

Một nút vẽ `samples=37, value=[0,36,1]` trong ví dụ slide có 37 mẫu với số đếm lớp tương ứng. Tỷ lệ (0,36/37,1/37) cho Gini $1-(36/37)^2-(1/37)^2\approx0.052593$ và entropy≈0.179256 bit. `class` là nhãn được chọn theo quy tắc mô hình. Ở đầu ra phần mềm khác, value có thể được chuẩn hóa hoặc gắn trọng số; cần đọc quy ước, không nhận mặc định nó luôn là số đếm thô.

## Naive Bayes với thuộc tính phân loại: đối chiếu ví dụ trong slide

Slide S06 trang 34–36 dùng 14 hồ sơ, lớp mua có 9 và không mua có 5. Với hồ sơ mới có tuổi youth, thu nhập medium, student=yes và credit=fair, các tần số có điều kiện được cho như sau:

|Đại lượng|Lớp mua|Lớp không mua|
|---|---|---|
|Tiên nghiệm|9/14|5/14|
|Tuổi youth|2/9|3/5|
|Thu nhập medium|4/9|2/5|
|Student=yes|6/9|1/5|
|Credit=fair|6/9|2/5|

Giả định độc lập **khi biết lớp** cho điểm lớp mua $q_1=(9/14)(2/9)(4/9)(6/9)(6/9)\approx0.028219$ và điểm không mua $q_0=(5/14)(3/5)(2/5)(1/5)(2/5)\approx0.006857$. Vì $q_1>q_0$, dự đoán lớp mua. Nếu cần hậu nghiệm theo mô hình, chuẩn hóa $q_1/(q_1+q_0)\approx0.804505$. Hai q là điểm xác suất đồng thời chưa chuẩn hóa theo hồ sơ, không phải hai xác suất hậu nghiệm có tổng bằng 1. Ví dụ chưa làm trơn; nếu gặp số đếm 0 thì phải nêu cách ước lượng/làm trơn mới.

## Hệ luật, cắt tỉa và khả năng mở rộng

Với luật R dự đoán lớp c, coverage có thể báo là số mẫu thỏa tiền đề hoặc tỷ lệ số đó trên toàn tập. Accuracy của luật bằng số mẫu đúng lớp c trong số mẫu được luật bao phủ. Một luật bao phủ ba mẫu và đúng cả ba có accuracy=1 nhưng chưa đáng tin như một luật có nhiều bằng chứng; phải xét support và đánh giá ngoài tập sinh luật.

Sequential covering chọn lớp, bắt đầu với điều kiện rỗng, thêm điều kiện để cải thiện chất lượng, cắt tỉa luật trên dữ liệu thích hợp, rồi loại/giảm trọng số các mẫu đã được giải thích theo quy tắc của thuật toán và lặp. Việc loại mọi mẫu được bao phủ và việc chỉ loại mẫu dương là hai thiết kế khác nhau. FOIL gain đánh giá mức tăng độ thuần lớp có xét số mẫu dương còn được giữ; CN2/RIPPER khác nhau về tìm kiếm và cắt tỉa. Luật lấy từ các đường gốc–lá của cùng một cây thường loại trừ nhau trước khi giản lược; bỏ điều kiện khi pruning có thể tạo chồng lấp.

Khi dữ liệu không vừa RAM, RainForest dùng các thống kê đếm thuộc tính–giá trị–lớp (AVC), BOAT dùng các mẫu bootstrap cùng kiểm chứng để giảm số lượt đọc dữ liệu. Khai phá trực quan có thể cho người dùng chọn phép chia qua phân bố lớp rồi kiểm tra lại bằng dữ liệu độc lập. Những chiến lược này nhắm chi phí và sự tương tác, không đổi định nghĩa entropy hay cho phép chọn cây theo test.

# Phân loại nâng cao và ensemble

**Ký hiệu trong chương.** k trong kNN là số láng giềng; C trong SVM là mức phạt vi phạm, $\gamma$ là tham số độ rộng kernel RBF. SVM dùng y∈{−1,1} trong hinge loss, logistic/BCE dùng y∈{0,1}. $W_l,b_l$ là trọng số và bias lớp l; $Z_l$ là đầu vào trước kích hoạt, H là ma trận kích hoạt lớp ẩn, P là ma trận xác suất đầu ra, $\Delta_l$ là đạo hàm theo $Z_l$. Trong AdaBoost, t là vòng học, $\epsilon_t$ là tỷ lệ lỗi có trọng số, $\alpha_t$ là trọng số learner, khác tốc độ học $\eta$.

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

## Một bước lan truyền ngược bằng số

Xét một mạng nhỏ chỉ có một đầu vào, một nút ẩn tanh và một đầu ra sigmoid. Với x=1, y=1, đặt trọng số vào nút ẩn bằng 0, bias ẩn bằng 0, trọng số ra bằng 1 và bias ra bằng 0. Truyền xuôi cho $z_1=0$, $h=\tanh0=0$, $z_2=0$, $p=1/2$ và BCE bằng $-\ln(1/2)\approx0.693147$.

Vì chỉ có một mẫu, $\delta_2=p-y=-1/2$. Gradient trọng số ra bằng $h\delta_2=0$, gradient bias ra bằng $-1/2$. Gradient tại nút ẩn bằng $\delta_1=\delta_2w_2(1-h^2)=-1/2$, nên gradient trọng số vào và bias ẩn đều bằng $-1/2$. Với tốc độ học 0.1, các tham số mới là trọng số vào 0.05, bias ẩn 0.05, trọng số ra 1 và bias ra 0.05.

Sau cập nhật đồng thời, $h=\tanh0.1\approx0.099668$, $p=\sigma(0.149668)\approx0.537347$, BCE≈0.621111. Cả truyền xuôi lẫn truyền ngược phải dùng tham số cũ khi tính gradient. Nếu cập nhật một trọng số rồi dùng giá trị mới để tính gradient các trọng số còn lại, ta đã thực hiện một quy tắc khác.

Với nhiều nút ẩn, gradient bias của lớp ẩn là tổng các hàng của $\Delta_1$, tương tự gradient bias đầu ra. Quy trình học gồm khởi tạo, truyền xuôi, tính loss, truyền ngược, cập nhật đồng thời và lặp theo tiêu chuẩn dừng. Kiểm tra shape của từng gradient và so sai phân tại vài tham số giúp phát hiện sai chain rule hoặc chia n hai lần.

## SVM, boosting và lựa chọn mô hình

Với siêu phẳng $w^Tx+b=0$, khoảng cách hình học của x đến biên là $|w^Tx+b|/\|w\|$. Khi chuẩn hóa hard-margin để các support vector nằm trên $w^Tx+b=\pm1$, độ rộng giữa hai biên là $2/\|w\|$. Ví dụ w=(2,0), b=-2 cho biên x1=1 và độ rộng margin=1. Dấu của hàm quyết định cho lớp, độ lớn chưa phải xác suất.

Trong AdaBoost nhị phân cổ điển, một weak learner có lỗi có trọng số $\epsilon=1/4$ nhận hệ số $\alpha=(1/2)\ln3\approx0.549306$. Trọng số mẫu sai nhân $e^{\alpha}$, mẫu đúng nhân $e^{-\alpha}$; tỷ số sai/đúng tăng gấp ba trước khi chuẩn hóa. Nếu lỗi không nhỏ hơn 1/2, learner không mang lợi thế theo cơ chế nhị phân này; phải xử lý theo quy tắc thuật toán, không tiếp tục áp dụng công thức một cách máy móc.

|Phương pháp|Cơ chế chính|Điểm cần kiểm soát|
|---|---|---|
|kNN|Bỏ phiếu theo các điểm gần|Thang đo, k, số chiều lớn|
|Logistic|Học ranh giới tuyến tính theo log-odds|Điều chuẩn, đặc trưng phi tuyến khi cần, hiệu chuẩn|
|SVM|Tối đa margin có phạt vi phạm|C, kernel, gamma và chi phí theo số mẫu|
|MLP|Học biểu diễn phi tuyến qua nhiều lớp|Khởi tạo, gradient, learning rate và quá khớp|
|Bagging/forest|Trung bình hoặc bỏ phiếu nhiều mô hình|Độ tương quan giữa mô hình, độ sâu, rò rỉ dữ liệu|
|Boosting|Bổ sung mô hình tuần tự để cải thiện loss|Learning rate, số vòng, nhiễu nhãn và dừng sớm|

Sự đánh đổi bias–variance mô tả sai số do mô hình quá cứng và do nhạy với mẫu học. Tăng độ phức tạp thường giảm lỗi huấn luyện nhưng có thể tăng biến thiên. Quy tắc lựa chọn cuối cùng phải dựa trên thiết kế thẩm định phù hợp và chi phí ứng dụng, không dựa vào độ phức tạp của tên thuật toán.

Một mẫu bootstrap cỡ n lấy có hoàn lại n lần từ n dòng gốc; vì có lặp, nó thường không chứa mọi dòng gốc. Xác suất một dòng không được chọn là $(1-1/n)^n$, tiến tới $e^{-1}\approx0.368$. Đó là cơ sở của out-of-bag khi lấy mẫu theo dòng độc lập phù hợp; nếu dữ liệu có nhóm hoặc thời gian thì phải cân nhắc đơn vị lấy mẫu. Random forest bổ sung ngẫu nhiên đặc trưng để giảm sự giống nhau giữa các cây, từ đó tăng lợi ích của việc tổng hợp.

## Ký hiệu mạng, hàm kích hoạt và các bước học cần phân biệt

Với n mẫu, d đặc trưng, h nút ẩn và một đầu ra: X có shape (n,d), $W_1$ là (d,h), $b_1$ là (1,h), H là (n,h), $W_2$ là (h,1), $b_2$ là (1,1), P và Y là (n,1). Các bias được cộng theo broadcasting. $\odot$ chỉ nhân từng phần tử, khác nhân ma trận. $\Delta_l$ là đạo hàm loss theo giá trị trước hàm kích hoạt ở lớp l; nó không phải phần dư theo mọi quy ước.

Sigmoid $\sigma(z)=1/(1+e^{-z})$ có đạo hàm $\sigma(z)[1-\sigma(z)]$; tanh có đạo hàm $1-\tanh^2z$; ReLU $\max(0,z)$ có đạo hàm 1 khi z>0 và 0 khi z<0, cần quy ước tại 0. Softmax cho lớp c là $p_c=e^{z_c}/\sum_je^{z_j}$; khi tính số nên trừ max logit trước phép mũ. BCE dùng y∈{0,1}: $L=-n^{-1}\sum_i[y_i\ln p_i+(1-y_i)\ln(1-p_i)]$. Kết hợp sigmoid và BCE cho gradient logit $(P-Y)/n$ như đã dùng.

Một epoch là một lượt qua toàn bộ tập huấn luyện; một bước cập nhật có thể chỉ dùng một minibatch. Nếu có 100 mẫu, batch size=20 và mỗi mẫu được dùng một lần thì một epoch có năm bước cập nhật. Backprop tính gradient bằng quy tắc dây chuyền; bộ tối ưu dùng gradient để cập nhật. Loss không được bảo đảm giảm ở mọi bước SGD hoặc với tốc độ học quá lớn. Early stopping chọn điểm dừng bằng dữ liệu thẩm định; các tham số cuối vẫn cần đánh giá trên test độc lập.

## Cụ thể hóa kNN, kernel và logistic

Cho điểm cần phân loại x=3.2 và tập (1,A),(2,A),(4,B),(9,B). Khoảng cách lần lượt 2.2,1.2,0.8,5.8. Với k=3, ba láng giềng là 4,2,1 và đa số chọn A. Nếu dùng trọng số $1/d$, tổng trọng số lớp A là $1/1.2+1/2.2\approx1.287879$, lớp B là $1/0.8=1.25$, vẫn chọn A nhưng rất sát. Khi khoảng cách bằng 0 phải có quy tắc riêng; thêm epsilon tùy ý có thể thay kết quả. kNN hồi quy dùng trung bình hoặc trung bình có trọng số của y các láng giềng, khác bỏ phiếu lớp.

Kernel tuyến tính là $K(x,z)=x^Tz$; đa thức là $(\gamma x^Tz+r)^q$ với cấu hình hợp lệ, q là bậc nguyên; RBF là $\exp(-\gamma\|x-z\|^2)$. “Ánh xạ lên chiều cao” là trực giác, không phải mọi kernel đều cần tạo một ma trận đặc trưng hữu hạn một cách tường minh. Trong soft-margin SVM, support vector có thể nằm trên margin, trong margin hoặc bị phân loại sai; định nghĩa chỉ bằng “điểm gần biên nhất” chưa bao quát trường hợp này.

Với logistic, $\log[p/(1-p)]=b+w^Tx$. Khi tăng đặc trưng j một đơn vị và giữ các đặc trưng khác, odds nhân $e^{w_j}$ theo mô hình; xác suất không tăng thêm một lượng cố định $w_j$. Nếu logit=0 thì p=0.5; nếu logit=$\ln3$ thì p=0.75. Hệ số và odds ratio vẫn cần điều kiện suy luận riêng nếu muốn diễn giải nhân quả.

## Các phương pháp nâng cao khác được nêu trong giáo trình

Phân loại đa lớp có thể dùng mô hình nhiều lớp trực tiếp, one-vs-rest với C bộ phân loại hoặc one-vs-one với $C(C-1)/2$ bộ. Với C=4, hai cách cần lần lượt 4 và 6 bộ. Đầu ra được phối hợp theo điểm/bỏ phiếu; các điểm từ nhiều mô hình không luôn cùng thang. ECOC gán mỗi lớp một mẫu đầu ra nhị phân và học các phân biệt tương ứng; dự đoán lớp theo mẫu gần nhất, nhằm tăng khả năng chịu lỗi của các bộ phân loại con. Đây là cách tổ chức bài toán phân loại, cần chọn và kiểm chứng thiết kế trên dữ liệu.

Case-based reasoning tìm ca quá khứ tương tự, tái sử dụng và điều chỉnh lời giải, rồi lưu ca mới khi đã kiểm chứng. Genetic algorithms mã hóa lời giải/luật thành cá thể, đánh giá độ thích nghi, chọn lọc, lai ghép và đột biến; cần tiêu chí thẩm định để không tối ưu khả năng ghi nhớ. Rough sets nhóm các đối tượng không phân biệt được theo thuộc tính hiện có: xấp xỉ dưới gồm các nhóm chắc chắn nằm trong lớp, xấp xỉ trên gồm các nhóm có thể thuộc lớp; phần chênh là vùng chưa quyết định. Fuzzy rules dùng mức thuộc cho các khái niệm như thu nhập cao, kết hợp bằng phép AND/OR đã chọn rồi phối hợp kết luận. Mức thuộc không tự là xác suất.

Phân loại dựa trên mẫu có thể dùng luật với nhãn ở vế phải hoặc biến mẫu thường xuyên thành đặc trưng cho một bộ phân loại khác. Hướng thứ hai cần chọn mẫu có sức phân biệt, không chỉ support lớn. Trong transfer learning, TrAdaBoost minh họa cách giảm ảnh hưởng các mẫu nguồn không phù hợp và tập trung vào dữ liệu đích; chuyển giao âm xảy ra khi dùng nguồn làm kết quả kém hơn phương án không chuyển giao. Học chủ động cần đánh giá cả chi phí gán nhãn lẫn chất lượng trên mẫu kiểm tra độc lập.

# Hồi quy và dự báo

**Ký hiệu trong chương.** y là đại lượng số cần dự đoán, $\hat y$ là dự đoán; phần dư ở đây quy ước $e=y-\hat y$. $\beta$ hoặc w là hệ số, intercept là $\beta_0$ hoặc b; $\epsilon$ là sai số ngẫu nhiên của mô hình. RSS/SSE là tổng bình phương phần dư, MAE và RMSE có cùng đơn vị y. $R^2$ dùng tổng bình phương quanh trung bình của tập đang chấm điểm. $\tau$ là mức phân vị; $\mu_i$ trong Poisson là kỳ vọng số đếm; c trong Tobit là mức kiểm duyệt; i,t trong dữ liệu bảng là thực thể và thời điểm.

## Mô hình, giả định và ý nghĩa của hệ số

Hồi quy dự đoán đại lượng số. Với mô hình tuyến tính $\hat y_i=b+\sum_jw_jx_{ij}$, phương pháp bình phương tối thiểu cực tiểu hóa tổng bình phương phần dư. Tuyến tính nghĩa là tuyến tính theo tham số; có thể dùng x² hoặc spline làm đặc trưng mà vẫn tuyến tính theo hệ số. Đa thức không tự trở thành một mô hình kinh tế phù hợp; ngoại suy ngoài miền quan sát có thể tăng nhanh vô lý.

Để dự đoán, cần quan hệ đủ ổn định giữa dữ liệu huấn luyện và môi trường sử dụng. Để suy luận về hệ số bằng công thức cổ điển, cần thêm điều kiện về ngoại sinh, cấu trúc sai số, hạng ma trận và lấy mẫu. Phương sai sai số thay đổi có thể làm sai công thức sai số chuẩn thông thường và giảm hiệu quả ước lượng, nhưng không tự làm mọi dự đoán vô dụng. Phần dư có trung bình khác 0 trên test có thể liên quan đến thay đổi phân phối, thiếu hệ số chặn hoặc đặc tả chưa phù hợp; cần kiểm tra thêm để xác định nguyên nhân.

Đa cộng tuyến làm hệ số không ổn định: sqft_above + sqft_basement gần hoặc bằng sqft_living trong dữ liệu nhà. Giữ cả ba có thể ít ảnh hưởng dự đoán đã điều chuẩn nhưng không diễn giải hệ số riêng như hiệu ứng giữ các thành phần khác không đổi nếu cấu trúc đại số không cho phép. VIF dựa vào hồi quy một đặc trưng theo các đặc trưng khác; VIF cao là tín hiệu chẩn đoán theo mục tiêu, không là quy tắc tự động xóa cột.

## Loss, độ đo và mô hình đối chứng

MAE=$n^{-1}\sum_i|y_i-\hat y_i|$ có cùng đơn vị y, ít nhạy cực trị hơn RMSE. RMSE=$\sqrt{n^{-1}\sum_i(y_i-\hat y_i)^2}$ phạt mạnh lỗi lớn. $R^2=1-\sum e_i^2/\sum(y_i-\bar y_{test})^2$ có thể âm trên tập kiểm tra nếu mô hình kém mô hình đối chứng dùng trung bình tập kiểm tra về mặt định nghĩa độ đo. Không nhầm mô hình đối chứng độ đo này với một mô hình được phép nhìn trung bình tập kiểm tra khi triển khai.

Trong các dự đoán hằng số, trung vị của train tối thiểu hóa MAE trên train, trung bình của train tối thiểu hóa sai số bình phương trên train. Khi đánh giá, so với baseline đã học từ train và kiểm tra lỗi theo nhóm giá/khu vực. MAPE không xác định khi y=0 và có thể bị chi phối bởi các giá trị mục tiêu gần 0; không chọn chỉ vì dễ diễn đạt phần trăm. Khi lấy log mục tiêu rồi muốn ước lượng kỳ vọng theo đơn vị gốc, cần xử lý sai lệch do phép đổi ngược.

## Dự báo theo thời gian và prediction interval

Holdout thời gian trả lời khả năng dự báo giai đoạn sau trong cùng quá trình. Chia random có thể cho điểm đẹp do tập huấn luyện chứa thông tin ở mọi thời kỳ, không trả lời tương lai. Cần tách theo ngày hoặc nhóm phù hợp, tránh cùng thực thể xuyên split nếu mục tiêu là thực thể mới. LAB-REG chỉ giữ lần bán cuối mỗi id và chia theo ngày duy nhất; lựa chọn này thay đổi quần thể và được công bố.

Prediction interval bao phủ giá trị cá thể mới, rộng hơn khoảng tin cậy cho trung bình có điều kiện. Công thức OLS cổ điển cần giả định; quantile regression học các quantile nhưng cần kiểm tra crossing và coverage. Conformal split tạo khoảng từ quantile phần dư trên calibration độc lập dưới exchangeability; bảo đảm đó không tự áp cho chuỗi thời gian drift. Không lấy ±1.96*RMSE và gọi là khoảng tin cậy 95% trong mọi bài.

Ví dụ giả định tập huấn luyện y=(100,200,300). Mô hình đối chứng median=200. Nếu tập kiểm tra=(150,500), dự đoán hằng (200,200), MAE=(50+300)/2=175, RMSE≈215.06. Hai độ đo khác nhau vì lỗi lớn được bình phương. Lời giải này dùng để kiểm tra định nghĩa, không là kết quả trên bản dữ liệu cố định nhà.

## Hồi quy tuyến tính đơn: từ dữ liệu đến kết luận

Cho ba điểm (1,1), (2,2), (3,2), xét $\hat y=b+wx$ theo bình phương tối thiểu. Có $\bar x=2$, $\bar y=5/3$ và
$$w=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2}
=\frac{1}{2},\qquad b=\bar y-w\bar x=\frac23.$$

Các dự đoán lần lượt là 7/6, 5/3, 13/6; phần dư y trừ dự đoán là -1/6, 1/3, -1/6. Vì vậy SSE=1/6, MAE=2/9≈0.222222, RMSE=$\sqrt{1/18}\approx0.235702$. Tổng bình phương quanh trung bình y là 2/3, nên $R^2=1-(1/6)/(2/3)=0.75$. Đây đều là chỉ số trên chính ba điểm dùng để fit; chúng chưa đo khả năng dự báo điểm mới.

Hồi quy bội dùng nhiều cột của X và cần ma trận đủ hạng nếu muốn nghiệm OLS duy nhất. Với Ridge theo mục tiêu $\|y-Xw\|^2+\alpha\|w\|^2$, nghiệm hình thức là $(X^TX+\alpha I)^{-1}X^Ty$ khi mọi hệ số trong w đều bị phạt; nếu có hệ số chặn không phạt thì thay ma trận phạt tương ứng. Khi lập trình, ưu tiên bộ giải tuyến tính ổn định thay vì tự lấy nghịch đảo.

Hồi quy đa thức bậc hai dùng các cột 1,x,x² và vẫn tuyến tính theo tham số; hồi quy có dạng $a\exp(bx)$ là phi tuyến theo b. Cây hồi quy chọn phép chia để giảm tổng sai số bình phương trong nút và dự đoán trung bình ở lá; forest lấy trung bình nhiều cây. Chúng biểu diễn tương tác mà không cần khai báo mọi tích, nhưng có thể khó ngoại suy xu hướng vượt miền đã học.

Độ phức tạp phải được chọn cùng điều chuẩn. Khi độ nhiễu và cỡ mẫu cố định, mô hình khớp hoàn hảo tập học có thể dự báo kém hơn mô hình đơn giản. Kiểm tra phần dư theo thời gian, giá trị dự đoán và các nhóm quan trọng giúp phát hiện dạng sai số mà một chỉ số tổng hợp che khuất.

## Các dạng hồi quy trong slide Chương 1

Ký hiệu $y_i$ là mục tiêu, $x_{ij}$ là đặc trưng j của đối tượng i, $\beta_j$ là hệ số, $\epsilon_i$ là sai số ngẫu nhiên trong mô hình và $e_i=y_i-\hat y_i$ là phần dư tính được sau fit. Sai số và phần dư có liên hệ nhưng không phải cùng một đối tượng. Với dữ liệu bảng dùng $y_{it}$ cho thực thể i tại thời điểm t; chỉ số i,t không được thay bằng thứ tự dòng tùy ý.

**Biến giả và dạng hàm.** Biến phân loại có M mức thường dùng M−1 biến giả khi mô hình có intercept và muốn tránh phụ thuộc tuyến tính hoàn hảo. Hệ số một mức là chênh lệch so mức tham chiếu khi giữ các biến khác theo mô hình. Với mô hình $\ln y=\beta_0+\beta_1x+\epsilon$, tăng x một đơn vị làm giá trị theo thang log thay $\beta_1$; hệ số nhân trên dự đoán theo thang gốc là $e^{\beta_1}$ trước các vấn đề đổi ngược kỳ vọng. Mô hình $\ln y=\beta_0+\beta_1\ln x+\epsilon$ có $\beta_1$ là độ co giãn theo dạng hàm. Cần x,y>0 khi lấy log. Mô hình có x² là tuyến tính theo hệ số dù quan hệ y–x cong; không gọi mọi đa thức là hồi quy phi tuyến theo tham số.

**Hồi quy phân vị.** Phân vị có điều kiện mức $\tau\in(0,1)$ được học bằng loss pinball $\rho_\tau(u)=u[\tau-\mathbf1(u<0)]$, trong đó $u=y-\hat y$ và $\mathbf1$ bằng 1 khi điều kiện đúng, bằng 0 khi sai. Với $\tau=0.5$, loss bằng một nửa trị tuyệt đối phần dư nên nghiệm dự đoán hằng là trung vị. Với $\tau=0.9$, dự đoán thấp 2 đơn vị có loss $0.9(2)=1.8$; dự đoán cao 2 có loss $(-2)(0.9-1)=0.2$. Mô hình phạt dự đoán thấp mạnh hơn để học phía trên phân phối. Hai phân vị dự đoán có thể tạo khoảng, nhưng phải kiểm tra tỷ lệ bao phủ và hiện tượng các đường phân vị cắt nhau.

**Poisson cho dữ liệu đếm.** Giả sử $Y_i\mid x_i\sim\operatorname{Poisson}(\mu_i)$ và $\ln\mu_i=\beta_0+x_i^T\beta$. Khi đó $P(Y_i=y)=e^{-\mu_i}\mu_i^y/y!$ với y=0,1,…; trung bình và phương sai có điều kiện đều bằng $\mu_i$ theo mô hình. Nếu $\beta_0=\ln2$ và một hệ số bằng $\ln1.5$, khi đặc trưng đó tăng từ 0 lên 1 thì số đếm kỳ vọng tăng từ 2 lên 3. Với mức phơi nhiễm khác nhau, có thể dùng log exposure làm offset đã biết. Quá phân tán hoặc quá nhiều số 0 có thể khiến Poisson cơ bản không phù hợp; không dùng chỉ vì y được lưu dạng số nguyên.

**Tobit cho kiểm duyệt.** Mô hình đơn giản có đại lượng tiềm ẩn $y_i^*=x_i^T\beta+\epsilon_i$, nhưng quan sát $y_i=\max(c,y_i^*)$ khi kiểm duyệt trái tại c. Các giá trị dưới c đều được ghi ở c; phần này đóng góp xác suất khối chứ không phải mật độ tại từng giá trị bị che. Ví dụ c=0 và các giá trị tiềm ẩn (-1,0.5,2) cho quan sát (0,0.5,2). Đây khác cắt cụt mẫu, nơi các quan sát dưới c biến mất hẳn, và khác dữ liệu tự nhiên có nhiều số 0 do một quyết định tham gia riêng. Tobit cổ điển còn có các giả định về sai số cần được xem xét.

**Hồi quy robust.** Huber loss dùng $\rho_\delta(e)=e^2/2$ khi $|e|\leq\delta$ và $\delta(|e|-\delta/2)$ ở ngoài. Với $\delta=1$, e=0.5 cho loss=0.125, e=3 cho loss=2.5 thay vì 4.5 của half-squared loss. Nó giảm ảnh hưởng của phần dư lớn nhưng không bảo đảm chống được mọi điểm có leverage cao. Hồi quy robust thay hàm mục tiêu; sai số chuẩn robust thay cách ước lượng bất định, thường giữ nguyên hệ số OLS. Hai nghĩa “robust” này không được dùng lẫn.

**PCR.** Principal component regression học tâm/scaler và PCA trên train, chọn số thành phần bằng thẩm định, rồi hồi quy y theo các tọa độ chính. Khi dự đoán phải dùng đúng phép đổi đã học. Thành phần ít phương sai vẫn có thể chứa tín hiệu y, nên PCR không tự tối ưu dự đoán chỉ nhờ giữ phần lớn phương sai X. PCA, chọn số thành phần và hồi quy phải cùng nằm trong CV.

## Hồi quy dữ liệu bảng và chuỗi thời gian

Pooled OLS dùng dạng $y_{it}=\beta_0+x_{it}^T\beta+\epsilon_{it}$ mà không đưa hiệu ứng riêng thực thể vào phần trung bình. Fixed effects dùng $y_{it}=a_i+x_{it}^T\beta+\epsilon_{it}$; trừ trung bình theo thực thể cho $y_{it}-\bar y_i=(x_{it}-\bar x_i)^T\beta+(\epsilon_{it}-\bar\epsilon_i)$. Biến không đổi theo thời gian của một thực thể biến mất sau phép trừ này, nên không thể ước lượng riêng hệ số của nó bằng within estimator chỉ từ dữ liệu đó.

Ví dụ thực thể A có x=(1,2), y=(3,5); B có x=(1,2), y=(7,9). Cả hai có x đã trừ trung bình bằng (-0.5,0.5) và y đã trừ trung bình bằng (-1,1). Hệ số within là $\beta=\sum\tilde x\tilde y/\sum\tilde x^2=2/1=2$. Hiệu ứng riêng ước lượng từ $\bar y_i-2\bar x_i$ cho A bằng 1 và B bằng 5. Ví dụ cho thấy chênh lệch mức giữa thực thể được tách khỏi biến thiên trong thực thể.

Random effects viết $a_i=\beta_0+u_i$ và đặt cấu trúc hiệp phương sai để học cả biến thiên giữa và trong thực thể; một giả định trọng tâm trong dạng cổ điển là $E[u_i\mid X_i]=0$. FE cho phép hiệu ứng riêng tương quan với các biến giải thích nhưng không tự giải quyết mọi nội sinh thay đổi theo thời gian. Sai số trong cùng thực thể thường phụ thuộc, nên suy luận cần cách ước lượng bất định phù hợp. Hiệu ứng thời gian có thể bổ sung để kiểm soát cú sốc chung. Chọn mô hình theo mục tiêu và giả định, không chỉ theo R²; đánh giá dự đoán phải xét thực thể/thời kỳ mới như thiết kế ở Chương 11.

Hồi quy chuỗi thời gian có thể dùng xu hướng, mùa vụ và độ trễ. Với $y_t=\beta_0+\phi y_{t-1}+\epsilon_t$, dự báo một bước dùng y gần nhất đã biết; dự báo nhiều bước có thể phải dùng dự báo trước làm đầu vào. Tự tương quan và thay đổi chế độ ảnh hưởng sai số, kiểm định và khả năng ngoại suy. ARIMA, mô hình trạng thái, hồi quy sống sót và các GLM khác là các hướng mở rộng trong tổng quan phương pháp thống kê của giáo trình; không thể chọn chỉ từ tên mô hình mà bỏ phân phối mục tiêu, kiểm duyệt, thời điểm và thiết kế lấy mẫu.

# Đánh giá, chọn mô hình và giới hạn thống kê

**Ký hiệu trong chương.** TP/FP/FN/TN là các số đếm sau khi đã chọn lớp dương. Precision và recall có mẫu số khác nhau; P,R trong $F_\beta$ viết tắt hai chỉ số này. p là xác suất dự báo lớp dương; $C_{FP},C_{FN}$ là chi phí lỗi trong mô hình quyết định đã nêu. CV k phần chia dữ liệu, khác k láng giềng/cụm. Inner/outer là vòng lựa chọn/đánh giá của nested CV; train/validation/test là các vai trò, không tự được xác định chỉ bằng tỷ lệ chia.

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

## Ma trận nhầm lẫn và suy luận về ngưỡng

Quy ước hàng là nhãn thật, cột là nhãn dự đoán. Với TP=8, FP=2, FN=4, TN=86:

|Nhãn thật|Dự đoán dương|Dự đoán âm|Tổng|
|---|---|---|---|
|Dương|8|4|12|
|Âm|2|86|88|
|Tổng|10|90|100|

Accuracy=94/100=0.94. Precision=8/10=0.8 là tỷ lệ dương thật trong số cảnh báo dương. Recall=8/12=2/3 là tỷ lệ phát hiện trong số dương thật. Specificity=86/88≈0.977273. Balanced accuracy bằng trung bình recall của hai lớp, ở đây khoảng 0.821970. F1 dùng trung bình điều hòa precision và recall, được $2TP/(2TP+FP+FN)=8/11$.

Macro-F1 là trung bình F1 từng lớp, không phải F1 tính từ macro-precision và macro-recall. Trong bài một nhãn đa lớp có đủ tất cả lớp, micro-precision, micro-recall và micro-F1 trùng accuracy; điều này không áp nguyên xi cho multilabel hoặc tập con nhãn. Khi báo cáo phải ghi lớp dương và kiểu averaging.

Với xác suất đã hiệu chuẩn p, chi phí kỳ vọng của dự đoán dương là $C_{FP}(1-p)$; của dự đoán âm là $C_{FN}p$. Chọn dương khi chi phí thứ nhất nhỏ hơn thứ hai, suy ra ngưỡng $C_{FP}/(C_{FP}+C_{FN})$. Nếu FP tốn 1 và FN tốn 5, p=0.2 cho chi phí dương=0.8, âm=1 nên chọn dương. Khi hòa có thể dùng một trong hai quyết định theo quy tắc định trước.

## Trình tự kiểm định chéo và chọn siêu tham số

Giả sử có 800 mẫu huấn luyện và 200 mẫu kiểm tra cuối, dự định thử ba giá trị C bằng CV bốn phần. Mỗi cấu hình được fit bốn lần trên các phần huấn luyện bên trong 800 mẫu, tương ứng 12 lần fit đánh giá; refit cấu hình tốt nhất trên cả 800 mẫu thêm một lần. Hai trăm mẫu cuối không tham gia học scaler, chọn C hay chọn ngưỡng. Nếu cần đánh giá khách quan chính quá trình thử ba C mà không có test riêng, đặt toàn bộ search trong vòng ngoài của nested CV.

Trong chuỗi thời gian, phần huấn luyện phải đứng trước phần thẩm định, và khoảng cách giữa hai phần có thể cần tăng khi nhãn tích lũy trong một cửa sổ tương lai. Trong dữ liệu khách lặp, chia theo nhóm cần giữ toàn bộ một khách về cùng phía nếu mục tiêu là khách mới. Không có một thao tác shuffle nào tự giải quyết đồng thời hai cấu trúc này.

## Các độ đo và quy trình so sánh còn thiếu

Error rate bằng $(FP+FN)/n=1-\text{accuracy}$. Với lớp dương đã xác định, FPR=$FP/(FP+TN)=1-\text{specificity}$, FNR=$FN/(TP+FN)=1-\text{recall}$. Tổng quát $F_\beta=(1+\beta^2)PR/(\beta^2P+R)$, trong đó P là precision, R là recall và $\beta>0$ điều chỉnh trọng tâm: $\beta>1$ nhấn recall, $\beta<1$ nhấn precision. Ký hiệu P,R trong công thức này không phải hai phân phối trong KL.

Với TP=8,FP=2,FN=4,TN=86 ở ví dụ trước, FPR=2/88≈0.022727, FNR=4/12=1/3. $F_2=5TP/(5TP+4FN+FP)=40/58\approx0.689655$. F1 hoặc F2 không có tính tối ưu phổ quát cho mọi dữ liệu mất cân bằng; chọn độ đo theo chi phí, ngân sách và lớp quan tâm. Một mô hình có AUC=0.5 chưa có khả năng xếp hạng hơn mức ngẫu nhiên theo chỉ số đó, nhưng không từ riêng con số này kết luận mọi tính chất dự đoán đều ngẫu nhiên.

Để tính ROC bằng tay, sắp điểm mô hình giảm dần, đi từ ngưỡng trên điểm lớn nhất xuống dưới điểm nhỏ nhất, tính TP/FP tích lũy rồi chia tổng dương/âm để được TPR/FPR. Những điểm bằng nhau phải được xử lý cùng ngưỡng. AUC có thể tính từ diện tích hình thang của đường ROC hoặc xác suất xếp hạng một dương cao hơn một âm, với tie được tính nửa trong quy ước phổ biến. Đường PR cũng đổi theo ngưỡng nhưng dùng precision và recall, nên thể hiện rõ sự thay đổi precision khi lớp dương hiếm.

Random subsampling lặp các phép holdout khác nhau rồi tổng hợp; leave-one-out dùng n vòng, mỗi vòng giữ một mẫu. Chúng có chi phí và cấu trúc phụ thuộc khác nhau, không mặc định tốt hơn CV k phần. Bootstrap lấy có hoàn lại; ước lượng .632 trong sách phối hợp sai số trên tập học và sai số ngoài bootstrap theo trọng số 0.368 và 0.632 trong cơ chế cụ thể. Đó là một bộ ước lượng, không phải công thức áp cho bất kỳ hai con số train/test nào.

Khi so hai mô hình trên cùng dữ liệu, nên so chênh lệch ghép cặp theo đơn vị độc lập hoặc theo thiết kế đánh giá. Các phần CV có train chồng lấp nên t-test coi mọi điểm CV độc lập có thể cho độ tin cậy quá mức. McNemar dùng các trường hợp hai bộ phân loại bất đồng trên cùng test và vẫn cần điều kiện lấy mẫu phù hợp; không dùng nó để sửa mô hình sau khi đã xem test. Cỡ hiệu ứng, bất định và chi phí đều cần được báo cùng p-value nếu làm kiểm định.

Grid search duyệt các điểm trong lưới đã định; random search lấy mẫu các cấu hình từ miền/phân phối đã định. Tăng ngân sách tìm kiếm có thể tăng mức lạc quan của điểm tốt nhất trên cùng validation. Tất cả lựa chọn, kể cả đặc trưng, số chiều, ngưỡng và calibration, là một phần quy trình cần được đánh giá. SMOTE nội suy mẫu thiểu số trong không gian đặc trưng; phải thực hiện bên trong train của từng vòng, kiểm tra tính hợp lệ của biến phân loại và không làm thay tỷ lệ test bằng cách tạo mẫu nhân tạo trước chia tập.

# Phân cụm từ phân hoạch đến mật độ

**Ký hiệu trong chương.** k là số cụm khi phân hoạch, $C_j$ là tập điểm của cụm j, $z_i$ là nhãn gán, $\mu_j$ là centroid; medoid là một quan sát trong dữ liệu. $d(x,y)$ là độ bất tương đồng được chọn, J/SSE là hàm mục tiêu k-means. Trong DBSCAN, eps là bán kính và min_samples là số điểm tối thiểu với quy ước tính cả điểm xét; $N_\epsilon(p)$ là tập lân cận của p. Trong CF, N là số điểm, LS là tổng vector, SS là tổng bình phương chuẩn. a(i),b(i) là hai khoảng cách trung bình của silhouette, không phải hai điểm.

## Mục tiêu không giám sát và độ tương đồng

Phân cụm nhóm các đối tượng theo tiêu chuẩn tương đồng hoặc hàm mục tiêu đã chọn. Không có một phân hoạch “thật” duy nhất cho mọi nhiệm vụ. Khách giống theo tần suất mua có thể khác theo loại hàng hoặc giá trị. Thiết kế đặc trưng, thang đo và độ đo là một phần định nghĩa cụm. Không dùng nhãn thật để chọn k rồi báo chỉ số đối chiếu với nhãn bên ngoài như một kiểm chứng hoàn toàn độc lập.

k-means tối thiểu $J=\sum_i\|x_i-\mu_{z_i}\|^2$. Với nhãn cố định, trung bình là tâm tối ưu; với tâm cố định, gán về tâm gần nhất tối ưu. Hai bước không làm J tăng nên hội tụ về điểm dừng trong điều kiện hữu hạn thích hợp, nhưng không bảo đảm nghiệm tối ưu toàn cục. Một vòng Lloyd brute force tốn O(nkd), T vòng khoảng O(Tnkd), ngoài chi phí khởi tạo và lưu trung gian.

Ví dụ sáu điểm (0,0),(0,2),(2,0),(8,8),(8,10),(10,8), tâm đầu (0,0),(8,8). Bước gán chia đúng hai nhóm ba điểm; tâm mới (2/3,2/3) và (26/3,26/3). Trong nhóm đầu, bình phương khoảng cách là 8/9,20/9,20/9, tổng 16/3; nhóm thứ hai như vậy nên SSE=32/3. Lần gán tiếp giữ nguyên và dừng. LAB-KMEANS kiểm tra SSE và adjusted Rand so thư viện.

k-means++ chọn tâm theo xác suất tỷ lệ khoảng cách bình phương tới tâm gần nhất đã chọn; không phải luôn chọn điểm xa nhất. Multiple starts giảm rủi ro nghiệm xấu; MiniBatchKMeans dùng minibatch để giảm chi phí trên n lớn nhưng nghiệm có thể khác. Cụm rỗng cần quy tắc tái khởi tạo/giữ tâm, và quy tắc có thể khác giữa cài đặt.

## k-medoids, PAM, CLARA và CLARANS

Medoid là một quan sát thật tối ưu tổng độ bất tương đồng tới các điểm cùng cụm; có thể dùng độ đo khác Euclidean. PAM xây bộ medoid, gán điểm và xét việc đổi một medoid với một điểm chưa phải medoid để cải thiện hàm mục tiêu. Không so trực tiếp giá trị tổng khoảng cách trong hàm mục tiêu của PAM với SSE của k-means như cùng đơn vị. LAB-MEDOID liệt kê mọi swap trên dữ liệu nhỏ, dừng khi không có cải thiện.

CLARA chạy k-medoids trên nhiều mẫu rồi đánh giá medoids trên toàn dữ liệu để mở rộng theo n; có thể bỏ nhóm nhỏ không lọt mẫu. CLARANS tìm ngẫu nhiên trên đồ thị các bộ medoid và các lân cận swap để giảm việc xét toàn bộ; số lần khởi động và số láng giềng điều khiển đánh đổi. Đây là thuật toán tìm kiếm khác nhau, không phải chỉ đổi random_state của k-means.

## Phân cấp, BIRCH và CHAMELEON

Agglomerative bắt đầu mỗi điểm một cụm và gộp dần; divisive bắt đầu một cụm rồi tách. Single linkage dùng khoảng cách cặp gần nhất, dễ chaining; complete dùng xa nhất, thiên cụm gọn; average dùng trung bình các cặp; Ward tối thiểu tăng SSE và cần khoảng cách Euclidean thích hợp. Dendrogram height là độ bất tương đồng/tiêu chí gộp, không phải xác suất hai nhóm khác nhau.

Khoảng cách toàn cặp và linkage tổng quát có thể tốn O(n²) bộ nhớ, một số chiến lược thời gian cao hơn tùy implementation. BIRCH nén các nhóm con bằng clustering feature CF=(N,LS,SS), trong đó LS tổng vector, SS tổng bình phương chuẩn theo quy ước. CF cộng được nên tính centroid và radius mà không lưu từng điểm; ngưỡng và thứ tự nạp ảnh hưởng cây CF. Có thể phân cụm tiếp các nhóm con đã nén.

CHAMELEON xây graph kNN, phân hoạch thành subclusters rồi gộp theo relative interconnectivity và relative closeness, nhằm thích ứng hình dạng/mật độ. Cần xây dựng đồ thị, công cụ phân hoạch và các tiêu chí chuẩn hóa, không thể gọi linkage Euclidean thông thường là CHAMELEON. Tài liệu dùng nó để so chiến lược, chưa triển khai đầy đủ thuật toán này trong notebook; ma trận ghi rõ giới hạn đó.

## DBSCAN và OPTICS

Với eps, $N_\epsilon(p)$ là lân cận đóng có tính cả p. Điểm lõi có ít nhất min_samples điểm trong lân cận; điểm biên không phải lõi nhưng nằm trong lân cận của một điểm lõi; nhiễu không được nối vào cụm. Khả năng tiếp cận theo mật độ (density-reachability) có hướng khi mở rộng qua chuỗi điểm lõi. Liên thông theo mật độ (density-connected) yêu cầu hai điểm cùng tiếp cận được từ một điểm gốc thích hợp. Hai điểm biên gần nhau không tự nối hai cụm nếu không có đường qua các điểm lõi.

Thuật toán duyệt điểm chưa thăm; nếu không điểm lõi đánh dấu nhiễu tạm, nếu điểm lõi mở queue láng giềng và mở rộng qua các điểm lõi. Điểm biên từng nhiễu có thể được gán sau. LAB-DBSCAN dùng distance matrix O(n²) và đối chiếu ARI=1 trên moons. Cài có index lân cận có thể tốt hơn trong điều kiện thuận lợi; scikit-learn DBSCAN vẫn có trường hợp bộ nhớ O(n²), không tuyên bố luôn O(n log n).

OPTICS tính core distance (khoảng cách lõi) và reachability ordering để biểu diễn cấu trúc nhiều mức mật độ. Ordering không tự là một phân hoạch cuối; cần xi extraction hoặc eps extraction. Mật độ rất khác nhau, số chiều lớn và việc chọn độ đo vẫn là thách thức. Silhouette chỉ trên non-noise cần báo k và tỷ lệ nhiễu; không được loại phần khó rồi chỉ báo độ đo đẹp của phần còn lại.

## Đánh giá và độ ổn định

Silhouette của i dùng a(i) là khoảng cách trung bình trong cụm, b(i) là trung bình nhỏ nhất tới cụm khác: $s(i)=[b(i)-a(i)]/\max(a(i),b(i))$. Cần ít nhất hai cụm và không phải mỗi điểm một cụm. Giá trị cao phù hợp mục tiêu cụm gọn và cách biệt của độ đo đang dùng; có thể đánh giá không tốt cụm phi lồi dù cấu trúc nghiệp vụ có ích. Davies-Bouldin càng thấp thường càng tốt theo tiêu chí phân tán trong cụm và cách biệt giữa cụm; Calinski-Harabasz càng cao theo tỷ lệ giữa/trong cụm, không so tùy tiện giữa các cách biểu diễn khác nhau.

ARI so hai phân hoạch có điều chỉnh cơ hội ngẫu nhiên, bất biến hoán vị nhãn. Nếu không nhãn đối chiếu đáng tin cậy, so các seed cho thấy độ ổn định thuật toán, không là accuracy. Bootstrap stability kiểm tra độ bền với lấy mẫu, khác seed stability. Elbow chỉ là heuristic; khi không có khuỷu rõ, không được ép hình để tuyên bố k tối ưu. Đánh giá cuối cần mô tả đặc trưng cụm, khả năng sử dụng để ra quyết định và kiểm nghiệm tác động ngoài độ đo hình học.

## Ba cách phân cụm qua các bước tính cụ thể

**k-means.** Với sáu điểm trong ví dụ ở đầu chương và hai tâm khởi tạo (0,0), (8,8), sau bước gán có hai nhóm rõ ràng. Vết cập nhật giúp phân biệt objective trước và sau khi tối ưu tâm:

|Trạng thái|Tâm nhóm 1|Tâm nhóm 2|SSE|
|---|---|---|---|
|Khởi tạo và gán lần đầu|(0,0)|(8,8)|16|
|Tính lại trung bình|(2/3,2/3)|(26/3,26/3)|32/3|
|Gán và cập nhật tiếp|Không đổi|Không đổi|32/3|

SSE giảm vì mỗi tâm mới là nghiệm tối ưu khi giữ nhãn. Nếu chọn khởi tạo khác, thuật toán vẫn có thể đến một nghiệm cục bộ khác. Tâm không bắt buộc là điểm quan sát.

**k-medoids.** Cho các điểm một chiều 0,2,3,9,10 và hai medoid ban đầu 0,10, mục tiêu tổng khoảng cách tuyệt đối là $0+2+3+1+0=6$. Thử đổi medoid 0 thành 2, bộ đại diện mới là 2,10, chi phí bằng $2+0+1+1+0=4$. Swap này được chấp nhận. PAM còn xét các swap hợp lệ khác trước khi kết luận không còn cải thiện. Tại một cụm một chiều với khoảng cách tuyệt đối, trung vị là nghiệm đại diện tốt; medoid phải là quan sát thực, còn trung bình có thể nằm ngoài tập.

**Phân cấp.** Cho các điểm 0,2,5,9. Lần đầu single và complete đều gộp 0 với 2. Sau đó single-link có khoảng cách từ {0,2} tới 5 bằng 3, nhỏ hơn khoảng cách 5 tới 9 bằng 4 nên kéo 5 vào cụm đầu. Complete-link có khoảng cách từ {0,2} tới 5 bằng 5 nên gộp 5 với 9 trước. Cùng dữ liệu và cùng lần gộp đầu vẫn có cây phân cấp khác nhau do định nghĩa linkage.

Ward dùng mức tăng SSE khi gộp A,B:
$$\Delta(A,B)=\frac{n_An_B}{n_A+n_B}\|\mu_A-\mu_B\|^2.$$
Không đồng nhất mọi chiều cao do phần mềm vẽ với chính $\Delta$: một số quy ước hiển thị có phép đổi tỷ lệ/căn. Cần đọc định nghĩa linkage của công cụ trước khi so số.

## DBSCAN: bảng lân cận, lõi, biên và nhiễu

Cho các điểm 0, 0.1, 0.2, 0.3, 1, 2, 2.1, 2.2 trên trục số, eps=0.11 và min_samples=3, tính cả chính điểm đang xét. Có các kết quả:

|Điểm|Số điểm trong lân cận|Vai trò|Cụm cuối|
|---|---|---|---|
|0|2|Biên|1|
|0.1|3|Lõi|1|
|0.2|3|Lõi|1|
|0.3|2|Biên|1|
|1|1|Nhiễu|Không thuộc cụm|
|2|2|Biên|2|
|2.1|3|Lõi|2|
|2.2|2|Biên|2|

Hai điểm lõi 0.1 và 0.2 nối nhau nên cùng cụm và nhận hai điểm biên 0,0.3. Cụm thứ hai phát triển từ lõi 2.1. Điểm 1 nằm xa mọi lõi nên giữ nhãn nhiễu. Nếu chỉ biết “hai điểm cách nhau dưới eps” thì chưa đủ kết luận hai cụm phải nhập lại: đường mở rộng cần đi qua các điểm lõi. Điểm biên nằm gần hai cụm có thể được gán theo thứ tự duyệt, nhưng không làm nối hai thành phần lõi thành một.

Core distance trong OPTICS là khoảng cách đủ để chứa min_samples điểm; reachability của một điểm từ một điểm lõi trước đó lấy giá trị lớn hơn giữa core distance của điểm lõi và khoảng cách hai điểm. Sắp thứ tự theo reachability giúp nhìn các vùng đặc và thưa ở nhiều mức, sau đó mới trích cụm bằng quy tắc đã chọn.

## Định nghĩa chặt các bước gán cụm và thước đo

Trong k-means, $z_i\in\{1,\ldots,k\}$ là nhãn cụm của điểm i, $\mu_j$ là vector tâm cụm j. Bước gán tính $z_i=\arg\min_j\|x_i-\mu_j\|^2$; bước cập nhật tính $\mu_j=|C_j|^{-1}\sum_{i\in C_j}x_i$ khi cụm không rỗng. J/SSE cộng **bình phương** khoảng cách; dùng khoảng cách không bình phương thì trung bình không còn là nghiệm tối ưu tổng quát. Chọn nhiều lần khởi tạo cần so cùng objective sau hội tụ; thời gian dừng, độ thay đổi tâm và thay đổi nhãn là các tiêu chuẩn dừng liên quan nhưng khác nhau.

Với phân cấp, single linkage là $\min_{x\in A,y\in B}d(x,y)$, complete là max của các cặp, average là $\sum_{x\in A,y\in B}d(x,y)/(|A||B|)$. Các cách này khác khoảng cách giữa hai centroid. Cắt dendrogram ở độ cao h tạo các nhóm theo những lần gộp đã xảy ra dưới h; có thể xây cây không biết k trước, nhưng vẫn cần tiêu chí chọn mức cắt để có phân hoạch cuối. Phân cấp xác suất trong sách đánh giá việc gộp bằng mô hình/hợp lý thống kê thay vì chỉ một linkage hình học, nhằm gắn cấu trúc cây với giả định sinh dữ liệu.

Đối với silhouette, $a(i)=\sum_{j\in C(i),j\ne i}d(i,j)/(|C(i)|-1)$: loại chính i khỏi mẫu số. $b(i)$ là giá trị nhỏ nhất của khoảng cách trung bình từ i tới mọi điểm của từng cụm khác. Ví dụ cụm một chiều {0,2} và {8,10}, tại i=0 có a=2, hai khoảng cách tới cụm khác là 8 và 10 nên b=9, silhouette=7/9≈0.777778. Cụm singleton thường được gán silhouette bằng 0 theo quy ước phần mềm; công thức a với mẫu số 0 tự nó không xác định.

Davies–Bouldin dùng độ phân tán trung bình $s_j$ của cụm j quanh tâm và khoảng cách tâm $M_{jl}$:
$$DB=\frac1k\sum_j\max_{l\ne j}\frac{s_j+s_l}{M_{jl}}.$$
Calinski–Harabasz dùng $W=\sum_j\sum_{i\in C_j}\|x_i-\mu_j\|^2$ và $B=\sum_j|C_j|\|\mu_j-\bar x\|^2$, rồi tính $CH=[B/(k-1)]/[W/(n-k)]$ khi các mẫu số phù hợp. Với {0,2} và {8,10}, các tâm là 1,9, $s_1=s_2=1$, nên DB=2/8=0.25; W=4, B=64, n=4, k=2 nên CH=32. Hai chỉ số thiên về cấu trúc gọn quanh tâm, cần thận trọng với cụm phi lồi.

Đánh giá ngoại tại dùng nhãn đối chiếu, chẳng hạn ARI/NMI hoặc các đếm cặp điểm. Với bảng liên hợp giữa cụm và nhãn có ô $n_{ab}$, tổng hàng $n_{a+}$, cột $n_{+b}$, đặt $I=\sum_{ab}\binom{n_{ab}}2$, $A=\sum_a\binom{n_{a+}}2$, $B=\sum_b\binom{n_{+b}}2$, $T=\binom n2$. Khi mẫu số khác 0,
$$ARI=\frac{I-AB/T}{(A+B)/2-AB/T}.$$
Đổi tên cụm không đổi các đếm này. Đánh giá tương đối so cấu hình/thuật toán/độ ổn định trên cùng thiết kế; nó không đồng nghĩa bắt buộc kiểm định giả thuyết. Nhãn đối chiếu cũng có thể đo một khía cạnh khác mục tiêu phân cụm nên phải giải thích quan hệ.

## Kiểm tra xu hướng phân cụm và DENCLUE

Một thuật toán như k-means vẫn trả k nhóm cho dữ liệu ngẫu nhiên đều; vì vậy cần kiểm tra xu hướng phân cụm trước khi đặt tên nghiệp vụ. Theo quy ước Hopkins gần cách trình bày trong giáo trình, lấy m điểm ngẫu nhiên trong miền tham chiếu và đo các khoảng cách u tới dữ liệu; lấy m điểm thật và đo khoảng cách w tới láng giềng khác chính nó. Đặt $H_{book}=\sum w/(\sum u+\sum w)$. Dữ liệu gần đều thường cho giá trị quanh 0.5; dữ liệu có tụ nhóm có thể cho giá trị gần 0 theo quy ước này. Một số tài liệu/phần mềm dùng đại lượng bù $1-H_{book}$ nên giá trị gần 1 mới chỉ tụ nhóm. Phải ghi miền tham chiếu, cách lấy mẫu và quy ước; nếu lấy cả hai loại điểm từ đúng các quan sát mà không tạo điểm tham chiếu thì đã đổi phép kiểm tra.

DENCLUE ước lượng mật độ bằng các hàm ảnh hưởng, thường là kernel Gaussian. Dạng KDE một chiều là $\hat f_h(x)=(nh)^{-1}\sum_iK[(x-x_i)/h]$, với K có tích phân 1 và h>0 là độ rộng làm trơn. Từ mỗi điểm, thuật toán đi theo hướng tăng mật độ để đến cực đại cục bộ gọi là density attractor; các cực đại dưới ngưỡng mật độ bị xem là nhiễu theo mô hình, còn các cực đại đủ cao nối được qua vùng mật độ đủ cao có thể cùng cụm. h quá nhỏ dễ tạo nhiều đỉnh cục bộ, quá lớn có thể gộp cấu trúc. Khác DBSCAN đếm lân cận theo eps, DENCLUE dùng bề mặt mật độ ước lượng; cả hai vẫn cần chọn biểu diễn và tham số.

# Phân cụm nâng cao: mô hình, lưới và ràng buộc

**Ký hiệu trong chương.** K là số thành phần hỗn hợp, $\pi_k$ là trọng số trộn không âm cộng bằng 1, $\mu_k,\Sigma_k$ là trung bình và hiệp phương sai. $r_{ik}$ là responsibility và $N_k$ là tổng responsibility cột k. Trong fuzzy c-means, $u_{ik}$ là mức thuộc, $c_k$ là tâm và m>1 là số mũ làm mờ. p trong AIC/BIC là số tham số tự do; $\ell$ là log-likelihood. Trong spectral, W là ma trận tương đồng, D là ma trận bậc chéo và I là ma trận đơn vị, khác tập dữ liệu D của chương khác.

## GMM và thuật toán EM

GMM giả $p(x)=\sum_{k=1}^K\pi_k\mathcal N(x\mid\mu_k,\Sigma_k)$, với pi không âm tổng 1. Một điểm có xác suất hậu nghiệm responsibility cho mọi component, không chỉ nhãn cứng. E-step tính $r_{ik}=\pi_kN(x_i\mid\mu_k,\Sigma_k)/\sum_l\pi_lN(x_i\mid\mu_l,\Sigma_l)$. M-step cập nhật $N_k=\sum_i r_{ik}$, $\pi_k=N_k/n$, $\mu_k=\sum_i r_{ik}x_i/N_k$, hiệp phương sai là trung bình có trọng số quanh mean mới.

EM không giảm hàm hợp lý trong điều kiện cập nhật chính xác, nhưng có nghiệm tối ưu cục bộ và hiệp phương sai suy biến nếu component ôm một điểm. Điều chuẩn hiệp phương sai, nhiều khởi tạo và kiểm tra sự hội tụ cần thiết. AIC=2p-2logL, BIC=p log n-2logL cân bằng độ khớp với số tham số dưới giả định mô hình; chọn BIC thấp không chứng minh số phân khúc thật. LAB-ADVANCED tính một bước EM đối xứng trên (-2,-1,1,2); LAB-CLUSTER fit GMM nhiều K và báo BIC/AIC.

Fuzzy c-means tối thiểu $\sum_{ik}u_{ik}^{m}\|x_i-c_k\|^2$ với m>1, tổng membership mỗi dòng=1. Membership cập nhật theo tỷ lệ khoảng cách, tâm là trung bình trọng số u^m. m gần1 thiên cứng, m lớn làm membership đều hơn. Membership fuzzy không tự là xác suất sinh dữ liệu; không dùng thay xác suất hậu nghiệm GMM khi tính risk kỳ vọng nếu không có lý do.

## STING, CLIQUE và subspace

STING chia không gian thành ô phân cấp, lưu số đếm và thống kê từng ô, lọc từ cấp thô tới mịn theo điều kiện truy vấn/mật độ. Ranh giới cụm bám cấu trúc ô và phụ thuộc độ phân giải. CLIQUE rời rạc từng chiều, tìm các ô có mật độ đủ cao trong subspaces bằng Apriori theo chiều, nối ô có mật độ đủ cao kề nhau rồi tạo mô tả gọn. Mọi projection của một ô có mật độ đủ cao trong không gian nhiều chiều có số đếm không nhỏ hơn nên có thể prune ứng viên.

LAB-GRID minh họa nối ô dày 2D; nó không có toàn bộ subspace enumeration/minimal description của CLIQUE và không lưu thống kê nhiều cấp của STING. Việc phân biệt này quan trọng: một plot ô màu không đủ chứng minh đã cài hai thuật toán gốc. Người học có thể bổ sung thí nghiệm sau khi hiểu ba bước khác nhau: discretize, chọn ô có mật độ đủ cao, nối và mô tả.

Subspace clustering tìm các cụm trong các tập chiều khác nhau; projected clustering gán subspace đặc trưng cho từng cụm; biclustering tìm nhóm hàng/cột đồng thời. Một global PCA không tương đương cả ba. PROCLUS dùng medoid và chiều liên quan theo cụm; CLIQUE dùng grid và mật độ trong các subspace. Nhiều tổ hợp chiều tạo kiểm định nhiều giả thuyết và chi phí mũ, cần giới hạn và tiêu chí ổn định.

## Ràng buộc và đồ thị

Must-link bắc cầu tạo component: A phải cùng B, B cùng C thì A cùng C. Cannot-link không bắc cầu. Nếu một cannot-link nằm trong cùng must-link component, hệ vô nghiệm. COP-KMeans gán từng điểm vào cụm gần nhất thỏa constraints và có thể thất bại nếu không có gán hợp lệ theo thứ tự, khác chứng minh không có nghiệm toàn cục. LAB-GRID liệt kê gán của ít component để có nghiệm chính xác mẫu nhỏ, chi phí $k^m$ nên không áp quy mô lớn.

Ràng buộc không gian như vật cản làm khoảng cách đường đi khác Euclidean; phải mô hình hóa graph đường đi hoặc khoảng cách tránh vật cản. Không ghép hai bờ sông chỉ vì tọa độ gần nếu tuyến vận chuyển không qua được. Graph clustering lại quan tâm connectivity, cut hoặc modularity. Modularity so số cạnh trong cộng đồng với null model, có resolution limit và phụ thuộc thuật toán; một community không tự là nhóm xã hội có ý nghĩa đã được xác nhận.

## Một vòng EM và công thức fuzzy c-means

Xét dữ liệu một chiều $x=(-2,-1,1,2)$, hai thành phần Gaussian có trọng số 1/2, trung bình (-1,1), phương sai đều bằng 1. Ở bước E, responsibility thuộc thành phần 1 có dạng $r_{i1}=1/(1+e^{2x_i})$:

|x|Responsibility 1|Responsibility 2|
|---|---|---|
|-2|0.982014|0.017986|
|-1|0.880797|0.119203|
|1|0.119203|0.880797|
|2|0.017986|0.982014|

Mỗi cột cộng bằng 2 nên trọng số hỗn hợp mới vẫn bằng 1/2. Bước M cho $\mu_1\approx-1.344825$, $\mu_2\approx1.344825$. Phương sai mới của mỗi thành phần khoảng 0.691447, được tính quanh trung bình mới bằng chính các responsibility vừa có. Đây là một vòng lặp; còn phải lặp đến tiêu chuẩn hội tụ và so nhiều khởi tạo khi cần. Nhãn cứng chỉ được lấy bằng argmax sau khi đã có phân phối mềm.

Với fuzzy c-means, khi không có khoảng cách bằng 0, cập nhật là
$$u_{ik}=\left[\sum_{j=1}^K
\left(\frac{\|x_i-c_k\|}{\|x_i-c_j\|}\right)^{2/(m-1)}\right]^{-1},\qquad
c_k=\frac{\sum_i u_{ik}^m x_i}{\sum_i u_{ik}^m}.$$
Nếu một điểm trùng tâm, phải xử lý riêng để tránh chia cho 0. Với m=2 và khoảng cách tới hai tâm lần lượt 1 và 2, mức thuộc tâm gần là $1/(1+1/4)=0.8$, tâm còn lại 0.2. Đây là độ thuộc theo hàm mục tiêu fuzzy, không phải xác suất hậu nghiệm từ một mật độ Gaussian.

## CF-tree, lưới và ràng buộc: điều gì được lưu lại?

Với hai điểm (0,0), (2,2), clustering feature của BIRCH là N=2, LS=(2,2), SS=8 khi SS là tổng bình phương chuẩn. Tâm bằng LS/N=(1,1), bán kính bình phương trung bình bằng $SS/N-\|LS/N\|^2=2$. Khi nhập hai microcluster, cộng các CF tương ứng; không cần giữ mọi điểm để tính lại những thống kê này. CF không lưu toàn bộ hình dạng phân phối nên việc nén vẫn có giới hạn.

STING giữ thống kê ở nhiều độ phân giải lưới; CLIQUE tìm các ô đủ đặc trong từng không gian con rồi tăng số chiều nhờ tính tỉa kiểu Apriori. Nếu chiếu một ô hai chiều xuống một chiều, số điểm trong ô chiếu không thể ít hơn ô gốc; do đó một ô chiếu không đủ ngưỡng cho phép loại mọi ô cao chiều nằm trong nó. Tuy nhiên, độ phân giải và biên ô có thể chia một nhóm thật thành các phần riêng.

Với must-link A–B, B–C và cannot-link A–C, không có nghiệm vì must-link buộc A,B,C cùng một thành phần. Ngược lại, cannot-link A–B và B–C không suy ra cannot-link A–C. Trước phân cụm có ràng buộc, kiểm tra tính nhất quán của các thành phần must-link giúp phát hiện trường hợp vô nghiệm từ dữ liệu ràng buộc.

## Hoàn chỉnh công thức EM và cách đọc AIC/BIC

Với d chiều, $\mathcal N(x\mid\mu,\Sigma)=(2\pi)^{-d/2}|\Sigma|^{-1/2}\exp[-(x-\mu)^T\Sigma^{-1}(x-\mu)/2]$ khi hiệp phương sai xác định dương. $\pi_k$ là trọng số trộn, $r_{ik}$ là xác suất hậu nghiệm điểm i thuộc thành phần k, $N_k=\sum_i r_{ik}$ là cỡ mẫu mềm. Sau khi tính r ở bước E, bước M cập nhật
$$\pi_k=N_k/n,\qquad \mu_k=\frac{\sum_i r_{ik}x_i}{N_k},\qquad
\Sigma_k=\frac{\sum_i r_{ik}(x_i-\mu_k)(x_i-\mu_k)^T}{N_k}.$$
Trung bình $\mu_k$ trong công thức hiệp phương sai là **trung bình mới** của cùng bước M. Log-likelihood là $\ell=\sum_i\ln[\sum_k\pi_k\mathcal N(x_i\mid\mu_k,\Sigma_k)]$. Tính tổng xác suất quá nhỏ nên dùng log-sum-exp; $N_k=0$ hoặc ma trận suy biến cần xử lý chứ không tiếp tục chia.

Trong AIC/BIC, p là **số tham số tự do**, không mặc định bằng số đặc trưng d. GMM K thành phần với hiệp phương sai đầy đủ có $p=(K-1)+Kd+K d(d+1)/2$; K−1 là số trọng số độc lập do tổng bằng 1. Ví dụ K=2,d=2 cho p=1+4+6=11. Nếu n=100 và $\ell=-120$ thì AIC=262, BIC≈290.656872. Phải dùng cùng dữ liệu, cùng định nghĩa likelihood và mô hình ước lượng thích hợp khi so; covariance dạng diagonal/tied/spherical làm số tham số khác.

Ở ví dụ EM một chiều trước, tổng responsibility của thành phần đầu là 2. Tổng có trọng số $\sum_i r_{i1}x_i\approx-2.689649$ nên trung bình mới khoảng -1.344825; tổng bình phương lệch có trọng số khoảng 1.382893 nên phương sai mới khoảng 0.691447. Hiển thị đủ hai tổng này giúp kiểm tra vì sao không được lấy trung bình của riêng các điểm có nhãn cứng thuộc thành phần đầu.

## Biclustering, spectral và các phép giảm chiều trong slide

Bicluster tìm tập hàng I và tập cột J có cấu trúc chung, không nhất thiết giữ toàn bộ cột. Ví dụ các hàng (1,2,100), (2,3,-100), (50,70,0) có hai hàng đầu cùng tăng một đơn vị trên hai cột đầu nhưng khác mạnh ở cột ba. Một bicluster có thể là giá trị hằng, hằng theo hàng/cột, dịch chuyển/co giãn nhất quán hoặc cùng xu hướng. Với dữ liệu gene, I có thể là gene, J là điều kiện; tìm bằng tối ưu hoặc liệt kê có ràng buộc cần kiểm soát quy mô và kết quả tình cờ. Bicluster có thể chồng lấp, khác một phân hoạch cứng toàn bảng.

Spectral clustering xây ma trận tương đồng đối xứng W, đặt đường chéo 0 theo cấu hình và $D_{ii}=\sum_jW_{ij}$. Với các bậc dương, tạo $L_{sym}=I-D^{-1/2}WD^{-1/2}$, lấy k vector riêng ứng với trị riêng nhỏ nhất làm cột, chuẩn hóa mỗi hàng về độ dài 1 rồi phân cụm các hàng trong không gian mới. Cách dùng các vector riêng lớn nhất của $D^{-1/2}WD^{-1/2}$ là biểu diễn tương đương tương ứng. Nút bậc 0 cần quy tắc riêng. Kết quả phụ thuộc cách xây graph, scale tương đồng và k; ma trận toàn cặp có thể tốn O(n²) bộ nhớ.

t-SNE ưu tiên bảo toàn cấu trúc láng giềng để trực quan hóa, nhạy seed/perplexity và không bảo đảm khoảng cách xa hoặc kích thước các đám trên hình phản ánh đúng dữ liệu gốc. UMAP xây quan hệ láng giềng và tối ưu biểu diễn thấp chiều, cũng phụ thuộc metric và siêu tham số. Autoencoder học bộ mã hóa–giải mã để giảm loss tái tạo; nút thắt tạo biểu diễn thấp chiều nhưng còn cần kiểm tra nhiệm vụ sau đó. Chạy k-means trên một hình nhúng 2D có thể khai thác méo do phép nhúng; cần đánh giá ở biểu diễn phù hợp và qua độ ổn định. Các mục này bổ sung nguyên lý theo slide, không phải xác nhận đã thực nghiệm cả ba trên notebook hiện có.

Đồ thị có thể đo gần theo đường đi ngắn, tập láng giềng chung hoặc xác suất bước đi; nhóm theo cut hay modularity là các mục tiêu khác nhau. Ràng buộc còn có thể đặt trên kích thước/cân bằng cụm, vị trí tâm, thuộc tính và vật cản. Có ràng buộc chỉ ảnh hưởng mô hình, có ràng buộc cho phép tỉa tìm kiếm; phải kiểm tra tính khả thi và xem chúng là cứng hay có phạt mềm. Khoảng cách tránh vật cản cần mô hình hình học/đường đi, không chỉ thêm một cannot-link cho mọi cặp ở hai phía nếu thực tế vẫn có tuyến hợp lệ.

# Phát hiện ngoại lệ

**Ký hiệu trong chương.** k là số láng giềng theo LOF, $N_k(p)$ là tập láng giềng có quy tắc xử lý hòa, k-distance(o) đo tại chính o. reach là khoảng cách tiếp cận, lrd là mật độ tiếp cận cục bộ, LOF là tỷ số mật độ so láng giềng. Trong Isolation Forest, $\psi$ là cỡ mẫu con, h là độ dài đường đi, c là hệ số chuẩn hóa theo cỡ mẫu, không phải mật độ copula. Ngưỡng, điểm liên tục và nhãn cảnh báo là ba đại lượng khác nhau.

## Loại ngoại lệ và nguồn bằng chứng

Ngoại lệ toàn cục khác phần lớn toàn bộ tập; ngoại lệ theo bối cảnh chỉ khác trong bối cảnh, ví dụ doanh thu mùa thấp điểm so với cùng mùa; ngoại lệ tập thể là tập/chuỗi bất thường dù từng điểm không khác. Nhiễu là sai số hoặc biến thiên không quan tâm theo mục tiêu, nhưng không phải mọi nhiễu luôn vô nghĩa và mọi điểm ngoại lệ luôn chính xác. Cần tra nguồn trước quyết định sửa, giữ, cảnh báo hoặc điều tra [@han, ch. 12].

Supervised anomaly detection cần nhãn và có thể là bài toán phân loại với lớp dương hiếm. Unsupervised giả đa số có cấu trúc bình thường, không cần nhãn nhưng không tự có precision. Phát hiện tính mới (novelty detection) học từ tập huấn luyện chủ yếu gồm quan sát bình thường và chấm điểm mới; phát hiện ngoại lệ trong mẫu tìm những điểm khác phần còn lại. Quy tắc dùng LOF với novelty=True khác chế độ fit_predict mặc định; không sử dụng điểm đánh giá trên tập huấn luyện như hoàn toàn tương đương điểm mới.

## Phương pháp thống kê và proximity

Z-score và IQR dễ diễn giải một chiều nhưng có thể bỏ ngoại lệ nhiều chiều: điểm (5,5) có thể từng cột hợp lệ nhưng sai tương quan của dữ liệu tập trung gần đường y=-x, dù từng tọa độ vẫn nằm trong miền giá trị đã quan sát. Mahalanobis đo khoảng cách theo hiệp phương sai, nhạy ước lượng và giả định ellipsoid. Điểm bất thường dựa trên mật độ Gaussian cần kiểm tra mô hình; đuôi nặng tạo nhiều cảnh báo dù không lỗi.

kNN distance lấy khoảng cách tới láng giềng thứ k hoặc trung bình k láng giềng. LOF so mật độ tiếp cận cục bộ của điểm với láng giềng; reachability distance dùng max(k-distance của láng giềng, khoảng cách hiện tại) để ổn định. LOF>1 biểu thị mật độ địa phương thấp hơn, nhưng ngưỡng và k quyết định sensitivity. Các vùng mật độ khác nhau làm global distance ngưỡng không phù hợp.

## Isolation Forest và One-Class SVM

Isolation Forest chọn ngẫu nhiên đặc trưng và ngưỡng tách; điểm dễ cô lập có đường đi ngắn. Điểm bất thường được chuẩn hóa theo độ dài đường đi tham chiếu, không phải xác suất gian lận. Lấy mẫu con giúp giảm chi phí và hạn chế việc các ngoại lệ che lấp lẫn nhau (masking). `contamination` đặt ngưỡng theo giả định; chọn 5% rồi thu được gần 5% cảnh báo không chứng minh tỷ lệ bất thường thật bằng 5%.

One-Class SVM tìm miền bao phủ dữ liệu theo kernel, nu liên quan giới hạn tỷ lệ lỗi trên tập huấn luyện và support vectors theo điều kiện tối ưu, không đồng nhất chính xác với mọi tỷ lệ điểm ngoại lệ dự đoán. Thang đo/gamma quyết định hình dạng miền. Khi số chiều lớn, phép chiếu ngẫu nhiên hoặc phát hiện ngoại lệ trong không gian con có thể hữu ích, nhưng tạo thêm cơ hội chọn mẫu tình cờ; cần giải thích được đặc trưng nào tạo bất thường.

## Đánh giá khi thiếu nhãn

LAB-OUTLIER báo số điểm flagged và Jaccard giao/hợp các tập cảnh báo. Đồng ý giữa phương pháp không chứng minh đúng vì chúng có thể cùng thiên lệch. Không có nhãn đối chiếu đáng tin cậy thì không báo accuracy/F1. Có thể review một mẫu theo quy trình, đánh giá known injected anomalies có nhãn rõ là synthetic, kiểm tra ổn định ngưỡng và chi phí review. Các điểm bị gắn nhãn không được tự động xóa hoặc quy kết hành vi.

Tệp Nov2Temp có hai cột high/low nhưng thiếu timestamp và metadata đơn vị, nên không dựng câu chuyện dự báo nhiệt độ theo mùa hoặc tự gọi °C. Bản dữ liệu cố định 120 dòng chỉ dùng học cách chấm bất thường. Đối với dữ liệu bán lẻ, một đơn lớn có thể khách doanh nghiệp hợp lệ; kết luận cần chứng từ và bối cảnh nghiệp vụ.

## Công thức LOF và cách đọc điểm bất thường

Đặt $N_k(p)$ là tập láng giềng k của p, có thể lớn hơn k khi các khoảng cách ở biên bằng nhau. Với o là láng giềng, reachability distance là $\operatorname{reach}_k(p,o)=\max\{k\text{-distance}(o),d(p,o)\}$. Mật độ tiếp cận cục bộ và LOF là
$$\operatorname{lrd}_k(p)=\left[\frac{1}{|N_k(p)|}\sum_{o\in N_k(p)}\operatorname{reach}_k(p,o)\right]^{-1},\qquad
\operatorname{LOF}_k(p)=\frac{1}{|N_k(p)|}\sum_{o\in N_k(p)}\frac{\operatorname{lrd}_k(o)}{\operatorname{lrd}_k(p)}.$$

Nếu p có mật độ địa phương bằng 1, còn hai láng giềng đều có mật độ 2, thì LOF=2. Điểm này thưa hơn vùng lân cận theo tiêu chí đang dùng. Không có ngưỡng 2 đúng cho mọi dữ liệu; đây chỉ là ví dụ số để giải nghĩa tỷ số. Các điểm trùng nhau còn đòi quy tắc ổn định số khi khoảng cách trung bình bằng 0.

Isolation Forest dùng điểm nguyên lý $s(x)=2^{-E[h(x)]/c(\psi)}$, với $\psi$ là cỡ mẫu con và c là độ dài đường đi trung bình tham chiếu. Đường đi ngắn hơn cho s lớn hơn theo quy ước này. API có thể đổi dấu hoặc trừ ngưỡng để trả `score_samples` và `decision_function`; phải đọc quy ước đầu ra, không lấy mọi điểm lớn hơn là bất thường hơn. Trong scikit-learn, nhãn -1 biểu thị ngoại lệ và +1 biểu thị bình thường ở các estimator phát hiện ngoại lệ tương ứng.

Ứng dụng cần ghi bối cảnh. Doanh thu 100 triệu có thể cực trị toàn cục nhưng bình thường với cửa hàng lớn; một chuỗi giao dịch mỗi lần nhỏ có thể tạo ngoại lệ tập thể khi lặp quá dày. Một quy trình phù hợp là tạo điểm cảnh báo, chọn ngưỡng theo ngân sách kiểm tra, xác minh mẫu cảnh báo, thu nhãn đáng tin cậy và đánh giá lại. Tự xóa mọi cảnh báo có thể làm mất chính sự kiện cần nghiên cứu.

## Ví dụ LOF có đủ khoảng cách và mật độ trung gian

Cho bốn điểm một chiều 0,1,2,10 và k=2; tìm hai láng giềng **khác chính điểm đang xét**. k-distance của một điểm là khoảng cách tới láng giềng thứ k, không phải khoảng cách tới điểm có giá trị k. Với tập không gây hòa ở ranh giới cần thêm láng giềng, kết quả là:

|Điểm p|Hai láng giềng|k-distance(p)|lrd(p)|LOF(p)|
|---|---|---|---|---|
|0|1,2|2|2/3|0.875|
|1|0,2|1|1/2|4/3|
|2|1,0|2|2/3|0.875|
|10|2,1|9|2/17|119/24|

Tại p=10, reachability tới 2 là $\max\{k\text{-distance}(2),|10-2|\}=\max(2,8)=8$; tới 1 là $\max(1,9)=9$. Trung bình bằng 8.5 nên lrd=1/8.5=2/17. Mật độ hai láng giềng là 2/3 và 1/2; LOF bằng $[(2/3)/(2/17)+(1/2)/(2/17)]/2=119/24\approx4.958333$. Điểm này thưa rõ so các láng giềng theo k đã chọn, nhưng nhãn “sai dữ liệu” vẫn cần xác minh ngoài thuật toán.

Trong công thức Isolation Forest, $h(x)$ là số bước tách để cô lập x, $E[h(x)]$ là trung bình qua các cây, $\psi$ là cỡ mẫu con. Chuẩn hóa tham chiếu là $c(\psi)=2H_{\psi-1}-2(\psi-1)/\psi$ với $H_m=\sum_{j=1}^m1/j$ và $\psi\geq2$; đây là ký hiệu số điều hòa, khác entropy H. Các thư viện có thể xấp xỉ số điều hòa. Điểm s lớn theo công thức nguyên lý biểu thị đường đi ngắn hơn; không nhầm với chiều lớn/nhỏ của điểm mà API đã đổi dấu.

## Đủ các họ phương pháp ngoại lệ trong slide và sách

Ngoại lệ dựa trên cụm có ba hướng: điểm không thuộc cụm, điểm xa cụm gần nhất hoặc cả một cụm nhỏ/thưa khác các cụm lớn. Với hướng khoảng cách, có thể so $d(x,\mu_C)$ với khoảng cách trung bình của các điểm trong cụm C để tránh dùng một ngưỡng chung cho mọi mật độ. Ví dụ khoảng cách 6 so mức trung bình 2 cho tỷ số 3. Nó là một điểm cảnh báo tương đối, không mặc nhiên có xác suất đuôi tương ứng quy tắc ba sigma. Nhóm khách ít người có thể là phân khúc hợp lệ; coi mọi cụm nhỏ là ngoại lệ cần giả định và kiểm chứng.

Phương pháp thống kê tham số giả định dạng phân phối, còn phi tham số có thể dùng histogram hoặc KDE để ước lượng vùng mật độ thấp. Tham số độ rộng kernel hoặc bin ảnh hưởng mạnh số cảnh báo. Phương pháp khoảng cách có thể xác định ngoại lệ khi có quá ít láng giềng trong bán kính R; đếm theo vòng lặp lồng nhau tốn O(n²), các cấu trúc chỉ mục/lưới có thể giảm chi phí trong điều kiện phù hợp. Dùng phân cụm trước có thể nén việc so sánh nhưng chất lượng phụ thuộc chính thuật toán cụm.

Phát hiện theo bối cảnh tách biến xác định bối cảnh, như mùa/vùng, khỏi biến hành vi, như nhiệt độ/doanh số, rồi đánh giá bất thường có điều kiện theo bối cảnh. Ngoại lệ tập thể cần mô hình liên hệ/thứ tự, chẳng hạn nhiều giao dịch nhỏ xuất hiện dồn dập; chấm từng số tiền riêng có thể bỏ sót. Trong số chiều lớn, có thể tìm điểm nổi bật theo không gian con hoặc theo góc/tổ hợp thuộc tính; phải kiểm soát việc thử nhiều không gian và giải thích vì sao tổ hợp được chọn có ý nghĩa. Các thuật toán đồng ý với nhau chỉ là bằng chứng ổn định theo mô hình, không thay nhãn xác minh.

# Chuỗi, văn bản, đồ thị và dữ liệu phức tạp

**Ký hiệu trong chương.** $y_t$ là quan sát tại thời điểm t, lag h dùng $y_{t-h}$ đã sẵn có tại thời điểm dự báo. DF(t) trong TF-IDF đếm số văn bản có token t, không phải số lần token xuất hiện; n là số văn bản học từ vựng. Trong PageRank, $r_i$ là điểm nút i, $\alpha$ là xác suất tiếp tục theo liên kết và N là số nút. Trong Welford, M2 là tổng bình phương độ lệch đang được cập nhật, không phải phương sai đã chia mẫu số.

## Chuỗi thời gian, dòng dữ liệu và sequential patterns

Time series có autocorrelation, trend, seasonality và thay đổi chế độ. Đặc trưng lag1 của ngày t là y(t-1); rolling mean phải shift trước để không dùng y(t). Forecast horizon quyết định dữ liệu biết: dự báo từng bước có thể dùng actual ngày trước khi ngày đó đã diễn ra; dự báo một tháng từ hôm nay không được dùng actual của các ngày tương lai làm lag. LAB-TIME công bố đây là one-step evaluation với lag thực quan sát.

Seasonal naive dự đoán bằng cùng ngày mùa trước là mô hình đối chứng mạnh và rẻ. Không bỏ mô hình đối chứng rồi xem một regression bất kỳ là tiến bộ. Ngày vắng trong dữ liệu có thể là không bán hoặc không ghi nhận; reindex rồi fill 0 là giả định, không thực tế tự có. Bài thực hành giữ missing và chỉ dùng hàng có lịch sử đủ, đồng thời nêu quần thể ngày bị giới hạn.

Dòng dữ liệu không thể luôn lưu hết, nên dùng thống kê cập nhật, lấy mẫu hồ chứa (reservoir sampling), sketches và cửa sổ. Welford cập nhật số đếm n, delta=x-mean_old, mean_new=mean_old+delta/n, M2_new=M2_old+delta*(x-mean_new); phương sai mẫu=M2/(n-1). Nó ổn định hơn phép trừ hai số tổng bình phương lớn trong nhiều trường hợp và cần O(1) state cho một biến. Drift cần đổi cách học hoặc cửa sổ, không chỉ cập nhật mean mãi mãi.

Sequential pattern có thứ tự. Mẫu A→B xuất hiện khi có vị trí A trước B, không nhất thiết liền nhau trừ khi định nghĩa gap yêu cầu. Giỏ {A,B} không xác định thứ tự. PrefixSpan chiếu database theo tiền tố để tăng trưởng mẫu; SPADE dùng biểu diễn vertical với thông tin vị trí; brute-force subsequences tăng mũ theo độ dài. LAB-SEQUENCE chỉ liệt kê tới độ dài3 trên chuỗi nhỏ và đếm một lần mỗi chuỗi.

## Văn bản và web

Bag-of-words bỏ thứ tự dài; n-grams giữ thứ tự cục bộ. TF-IDF gán trọng số theo tần suất trong document và độ hiếm giữa documents; công thức IDF cụ thể có làm trơn phụ thuộc thư viện. Vocabulary, min_df và IDF phải fit trong tập huấn luyện. Tokenization tiếng Việt cần xử lý từ nhiều âm tiết và dấu, khác tiếng Anh trong spam bản dữ liệu cố định. Không dùng kết quả spam tiếng Anh để khẳng định đã hiểu tiếng Việt.

Stemming cắt hình thái theo heuristic, lemmatization dùng phân tích từ vựng/ngữ pháp; stopword removal có thể làm mất phủ định quan trọng. TF-IDF + linear model là mô hình đối chứng mạnh cho nhiều bài thưa, không cần luôn dùng deep model. Text clustering theo cosine cần kiểm tra zero vector. Web content mining phân tích nội dung; structure mining phân tích links; usage mining phân tích logs và phiên truy cập. Crawl phải tuân phạm vi truy cập, không làm notebook mặc định phụ thuộc endpoint có thể ngừng hoạt động.

## Graph, recommendation và không gian

Đồ thị có nút, cạnh, hướng, trọng số và có thể nhiều loại quan hệ. Degree đếm kết nối, weighted degree tổng trọng số; PageRank còn xét cấu trúc các nút gửi link, phụ thuộc damping và xử lý các nút không có cạnh đi ra. Betweenness dựa đường đi ngắn nên có thể khác vai trò nghiệp vụ nếu luồng thực không đi theo shortest path. Modularity communities là kết quả theo objective, không nhãn đối chiếu đáng tin cậy.

Graph giỏ hàng trong LAB-GRAPH đặt edge weight bằng số giỏ có cả hai item. Mặt hàng phổ biến tự có degree cao, nên cần null model hoặc chuẩn hóa trước kết luận association mạnh. Gợi ý item-item dựa co-occurrence là demo, chưa được đánh giá recommendation quality. Hệ thật cần tập huấn luyện/tập kiểm tra theo thời gian hoặc user, chỉ số precision@k/recall@k/NDCG, bài toán thiếu lịch sử khi người dùng hoặc mặt hàng mới xuất hiện, exposure bias và diversity; không dùng RMSE ratings như thước đo duy nhất cho mọi mục tiêu.

Tọa độ latitude/longitude trên cầu cần độ đo thích hợp. Haversine dùng radian, eps cho bán kính r là r/R_Earth. DBSCAN eps=1/6371 tương ứng xấp xỉ 1km nếu R_Earth=6371km; đây là mô hình cầu gần đúng, không thay khoảng cách đường đi. Spatial autocorrelation làm split random dễ lạc quan khi lân cận tập huấn luyện/tập kiểm tra quá gần; nên xem spatial holdout nếu dùng để dự đoán vùng mới.

## Đa phương tiện, sinh học và pattern phức tạp

Ảnh là tensor không gian, âm thanh có thời gian/tần số; biểu diễn raw pixel Euclidean không bất biến góc nhìn/ánh sáng. PCA tái tạo digits trong LAB-GRAPH tối ưu tái tạo MSE, không bảo đảm giữ ngữ nghĩa tốt nhất cho mọi tác vụ. Trích xuất đặc trưng, transfer representation và sequence model là các mở rộng cần dữ liệu và đánh giá riêng; không có lý do khẳng định hardware speedup từ notebook CPU này.

Trong sinh học, đếm k-mer tìm motif ngắn là bước mô tả; alignment xét match/mismatch/gap và quy tắc tính điểm; gene expression clustering có số chiều lớn và batch effects. LAB-SEQUENCE dùng DNA tạo để học đếm 3-mer, không nhận kết quả sinh học hoặc lâm sàng. Dữ liệu sinh học thật cần metadata, kiểm soát batch và quyền sử dụng; không suy chức năng chỉ từ một motif xuất hiện nhiều.

## Ví dụ mẫu tuần tự và TF-IDF

Cho ba chuỗi đơn mục theo thời gian: S1=A,B,C; S2=B,A,C; S3=A,C. Với support tối thiểu 2/3, mẫu có thứ tự A→C xuất hiện trong cả ba chuỗi nên support=1; A→B chỉ có trong S1 nên support=1/3 và bị loại. Nếu bỏ thứ tự rồi coi mỗi chuỗi là một giỏ, tập {A,B} xuất hiện trong S1 và S2 nên support=2/3. Hai bài toán khác nhau ngay trên cùng dữ liệu.

PrefixSpan bắt đầu từ các tiền tố đủ support. Khi chọn tiền tố A, cơ sở dữ liệu chiếu giữ phần hậu tố phía sau lần xuất hiện A thích hợp; tiếp tục tìm mục mở rộng đủ support để tạo A→C. Với chuỗi gồm các tập mục đồng thời, phải phân biệt thêm mục vào cùng sự kiện và thêm một sự kiện về sau. Thuật toán minh họa chỉ dùng chuỗi đơn mục không thay thế biến thể tổng quát này.

Với ba văn bản “mua sữa”, “mua bánh”, “mua sữa”, giả sử đã tách được ba token mua/sữa/bánh. Công thức IDF làm trơn dùng trong ví dụ scikit-learn là $\operatorname{idf}(t)=1+\ln[(1+n)/(1+\operatorname{df}(t))]$. Khi n=3, IDF của mua bằng 1, sữa bằng $1+\ln(4/3)$, bánh bằng $1+\ln2$. Từ ít gặp hơn có trọng số IDF lớn hơn; sau nhân TF còn có thể chuẩn hóa từng văn bản theo chuẩn L2. Trong code thật, cách tách từ quyết định token và phải được nêu rõ.

## Từ đặc trưng thời gian đến bài toán ứng dụng

Với dãy y=(10,12,14,16,18), đặc trưng trung bình hai bước trước tại t=3,4,5 lần lượt là 11,13,15. Tính `shift(1).rolling(2).mean()` cho đúng thứ tự đó. Nếu rolling trước mà dùng ngay tại cùng thời điểm, đặc trưng tại t=3 chứa 12 và 14, trong đó 14 chính là mục tiêu cần dự báo. Nếu dự báo nhiều bước từ một mốc duy nhất, phải dùng dự đoán trước hoặc mô hình nhiều bước cho những lag chưa được quan sát.

Trong kinh doanh, dữ liệu văn bản phục vụ phân loại phản hồi hoặc chủ đề; đồ thị phục vụ gợi ý và phân tích liên kết; dữ liệu không gian phục vụ vùng phục vụ và điểm bán; ảnh/âm thanh cần biểu diễn theo cấu trúc tương ứng. Mỗi ứng dụng phải quay về câu hỏi, đơn vị phân tích, baseline và thiết kế kiểm tra. Tên miền ứng dụng không tự chỉ ra mô hình phù hợp hay cho phép dùng thông tin tương lai.

PageRank lặp việc phân phối điểm của một nút cho các cạnh đi ra, kết hợp xác suất chuyển ngẫu nhiên. Ở đồ thị không trọng số, sau khi có quy tắc cho nút không có cạnh đi ra, dạng cập nhật cơ bản là $r_i=(1-\alpha)/N+\alpha\sum_{j\to i}r_j/\operatorname{outdeg}(j)$. Các nút không có cạnh đi ra thường được phân phối lại theo vector chuyển ngẫu nhiên. Điểm cao biểu thị vị trí quan trọng theo mô hình bước đi này, khác số kết nối đơn thuần.

Lấy mẫu hồ chứa cỡ k giữ một mẫu đều khi chưa biết tổng độ dài luồng: giữ k phần tử đầu, ở bước t>k chọn một vị trí nguyên đều từ 1 đến t; nếu vị trí không vượt k thì thay phần tử tại đó bằng phần tử mới. Một phần tử bất kỳ có xác suất k/t nằm trong mẫu sau t bước. Thống kê Welford và lấy mẫu hồ chứa giải quyết hai nhu cầu khác nhau: tóm tắt số học và duy trì mẫu đại diện của luồng.

## Các hướng khai phá dữ liệu phức tạp cần nhận diện

Tìm chuỗi tương tự có thể dùng khoảng cách giữa các điểm cùng thời điểm khi đã căn chỉnh; dynamic time warping cho phép ghép các vị trí khác nhau theo đường đi có ràng buộc để so chuỗi lệch nhịp. Nó không tự chứng minh hai chuỗi có cùng cơ chế. Phân tích xu hướng, mùa vụ, motif và dự báo là các nhiệm vụ khác nhau; một chu kỳ rõ trên dữ liệu học cần được kiểm tra ở thời kỳ chưa dùng lựa chọn.

Mẫu đồ thị con thường xuyên là cấu trúc cạnh/nút xuất hiện trong nhiều đồ thị hoặc theo định nghĩa tần suất đã chọn. So khớp cấu trúc và kiểm soát dư thừa khó hơn chỉ đếm item trong giỏ. Mạng xã hội còn có hướng, trọng số, loại quan hệ và thay đổi thời gian; cộng đồng hoặc trung tâm theo PageRank không tự là nhóm có quan hệ nhân quả. Truy xuất thông tin xếp hạng tài liệu theo truy vấn, còn khai phá văn bản tìm chủ đề, nhãn, mẫu hoặc ý kiến qua nhiều tài liệu. Từ đồng nghĩa, phủ định và ngữ cảnh là giới hạn của biểu diễn chỉ đếm từ.

Trong gợi ý, lọc dựa trên nội dung dùng thuộc tính item/người dùng; lọc cộng tác khai thác ma trận tương tác giữa người dùng và item; hệ lai kết hợp hai hướng. Dữ liệu chưa tương tác không nhất thiết là không thích, vì người dùng có thể chưa được nhìn thấy item. Cần chia theo thời điểm/câu hỏi dự đoán, xét cold-start và đánh giá top-k, độ đa dạng, độ bao phủ cùng mục tiêu nghiệp vụ. Kết quả gợi ý tương quan không đủ chứng minh việc hiển thị item làm tăng mua.

Phân tích sinh học dùng chuỗi ký hiệu, so khớp/alignment và ma trận biểu hiện gene; cần phân biệt motif xuất hiện nhiều với chức năng sinh học đã được xác nhận. Phân tích đa phương tiện dùng đặc trưng không gian, thời gian hoặc tần số để nối tín hiệu thô với ngữ nghĩa. Khai phá dữ liệu không gian–thời gian còn xét tính lân cận và phụ thuộc; hệ vật lý–số kết hợp cảm biến, quá trình vật lý và quyết định điều khiển. Tổng hợp thành bảng là bước biểu diễn có chủ đích, có thể làm mất thứ tự hoặc liên kết quan trọng.

## Ứng dụng và các quan điểm nền tảng trong chương cuối giáo trình

|Miền ứng dụng|Câu hỏi phân tích|Thiết kế đánh giá cần chú ý|
|---|---|---|
|Tài chính/ngân hàng|Rủi ro tín dụng, giao dịch bất thường|Thời điểm thông tin, nhãn đến muộn, chi phí lỗi và thay đổi phân phối|
|Bán lẻ/marketing|Combo, phản hồi chiến dịch, phân khúc|Giỏ/khách đúng đơn vị; kiểm chứng can thiệp khi muốn kết luận tăng mua|
|Viễn thông|Rời bỏ dịch vụ, tải mạng, hành vi sử dụng|Cửa sổ nhãn, dữ liệu khách lặp và giai đoạn tương lai|
|Khoa học/kỹ thuật|Cấu trúc gene, cảm biến, kiểm soát chất lượng|Thiết kế đo, sai số thiết bị, batch và kiểm chứng ngoài mẫu|
|Giám sát truy cập hệ thống|Cảnh báo hành vi khác mẫu bình thường|Nhóm sự kiện, mẫu hiếm, thay đổi hành vi và xác minh cảnh báo|

Đây là các dạng bài toán, không phải bằng chứng mọi ứng dụng đã có hiệu quả. Khai phá có thể hỗ trợ phát triển thuốc hoặc nghiên cứu khoa học, nhưng không cho phép bỏ các giai đoạn kiểm chứng cần thiết chỉ từ một ví dụ minh họa trong slide.

Các quan điểm nền tảng trong sách nhìn khai phá như giảm dữ liệu, nén thông tin, suy luận xác suất/thống kê, tối ưu lợi ích theo mục tiêu kinh tế hoặc truy vấn trên tập mẫu trong cơ sở dữ liệu suy diễn. Chúng giải thích vì sao các phương pháp khác nhau cùng được gọi là khai phá mà tối ưu những tiêu chí khác nhau. Khai phá trực quan cho người dùng điều hướng quá trình và xem kết quả; khai phá bằng âm thanh mã hóa đặc trưng/mẫu thành tín hiệu nghe được. Xử lý phân tán, dữ liệu luồng, khai phá đa loại dữ liệu và tích hợp vào sản phẩm là các hướng phát triển; mỗi hướng có chi phí, sai số và giới hạn riêng.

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

## Khung trình bày một kết quả học thuật

Một kết quả có thể được viết thành đoạn lập luận gồm bốn phần gắn liền nhau. Trước hết nêu câu hỏi cùng phạm vi: dự báo nhãn nào, cho ai, ở thời điểm nào. Tiếp đến mô tả cách đo và thiết kế đối chiếu: dữ liệu, quy tắc loại/giữ, phép chia, mô hình đối chứng và chỉ số. Sau đó trình bày kết quả bằng số và phân tích lỗi có liên quan. Cuối cùng giải thích kết quả cho phép kết luận đến đâu, giới hạn nào còn tồn tại và cần bằng chứng nào để áp dụng.

Ví dụ một mô hình spam có recall cao hơn baseline nhưng precision thấp hơn chưa đủ để gọi là tốt hơn chung. Nếu bộ phận vận hành chỉ kiểm tra được một số cảnh báo mỗi ngày, cần so chất lượng ở mức ngân sách đó; nếu chi phí chặn nhầm tin quan trọng lớn, cần điều chỉnh ngưỡng và kiểm tra nhóm lỗi. Câu kết luận phải nối với chi phí quyết định, không chỉ lặp lại thứ hạng F1.

Khả năng tái lập yêu cầu cả mã nguồn, cấu hình và mô tả dữ liệu. Khi dữ liệu không được chia sẻ, có thể lưu schema, quy tắc tạo biến, checksum được phép công bố và dữ liệu mô phỏng để minh họa. Khi công bố notebook, xóa thông tin riêng trong output và bảo đảm các bước chạy không phụ thuộc trạng thái ẩn của một phiên cũ. Đây là yêu cầu của quy trình nghiên cứu có thể kiểm tra.

## Diễn giải các tiêu chí công bằng và drift bằng mẫu số rõ ràng

Với nhóm g, selection rate là $P(\hat Y=1\mid G=g)$; demographic parity so tỷ lệ này giữa nhóm. Equalized odds so cả $P(\hat Y=1\mid Y=1,G=g)$ và $P(\hat Y=1\mid Y=0,G=g)$, tương ứng TPR và FPR theo nhóm. Calibration hỏi trong các dự đoán xác suất p của mỗi nhóm, tỷ lệ dương thật có phù hợp p không. Mẫu số của ba tiêu chí khác nhau; một mô hình đạt một tiêu chí chưa tự đạt các tiêu chí còn lại hoặc được xem là công bằng theo mọi mục tiêu.

Thống kê hai mẫu Kolmogorov–Smirnov là $D_{n,m}=\sup_x|F_n(x)-G_m(x)|$, với $F_n,G_m$ là hai CDF thực nghiệm và sup là giá trị chênh lệch lớn nhất trên miền. Nó đo thay đổi phân phối của một biến, không trực tiếp đo thay đổi $P(Y\mid X)$ hay giảm hiệu quả mô hình. Cỡ mẫu, phụ thuộc thời gian, nhiều phép thử và lựa chọn cửa sổ ảnh hưởng diễn giải. Cần nối cảnh báo với kiểm tra dữ liệu, hiệu quả có nhãn và quyết định cập nhật cụ thể.

## Quyền riêng tư, quy mô và việc khai phá được tích hợp trong sản phẩm

Khai phá phổ biến khắp nơi có thể được nhúng trong tìm kiếm, gợi ý, camera hoặc ứng dụng thường ngày, đôi khi người sử dụng không trực tiếp nhìn thấy bước khai phá. Vì vậy yêu cầu về quyền truy cập, mục đích sử dụng, tối thiểu hóa dữ liệu và kiểm tra tác động áp dụng cho toàn quy trình, không chỉ notebook. Làm ẩn tên không tự loại khả năng nhận diện từ các thuộc tính còn lại. Các kỹ thuật tổng hợp, kiểm soát truy cập và cơ chế bảo vệ quyền riêng tư cần được đánh giá theo mục tiêu cụ thể.

Slide S01 nhắc bối cảnh pháp lý Việt Nam. Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP đều ghi ngày có hiệu lực 01/01/2026 trên Cổng thông tin Chính phủ [@vnlaw; @vndecree]. Tài liệu này chỉ ghi nhận nguồn của nội dung học phần; khi thiết kế xử lý dữ liệu thật phải đối chiếu văn bản áp dụng cho hoạt động cụ thể, không suy quyền xử lý chỉ từ việc tệp đang công khai.

Khả năng mở rộng cần xét thời gian, bộ nhớ, truyền dữ liệu, chi phí và năng lượng. Nếu một thao tác tạo toàn bộ ma trận cặp thì chia việc cho nhiều máy không làm mất số lượng phần tử O(n²). Thuật toán tăng dần có thể giảm nhu cầu giữ dữ liệu nhưng phải theo dõi thay đổi phân phối và trạng thái học. Quy trình nghiên cứu cần ghi cả giả định, phiên bản, thay đổi dữ liệu và lý do chọn mô hình, để người khác có thể chất vấn kết luận.

Khi báo cáo nhóm theo các tiêu chí trong đề cương, cần có mục tiêu/bố cục rõ, dữ kiện hỗ trợ kết luận, hình và bảng dễ đọc, phân công có trách nhiệm và câu trả lời phản biện mạch lạc. Thuyết trình nên chọn kết quả chính, giải thích đơn vị/chỉ số và giới hạn trong thời lượng quy định; notebook và phụ lục cung cấp chi tiết để kiểm tra. Các biểu mẫu đánh giá chuẩn đầu ra/Bloom ở phụ lục đề cương là khung quản lý đào tạo, không phải thêm một thuật toán khai phá phải triển khai.

# Đọc code, thư viện và quy trình thực hành

## Cách đọc một lời gọi hàm

Mỗi lời gọi cần được đọc theo năm câu hỏi: đối tượng đầu vào có kiểu và kích thước gì; hàm học thông tin nào; tham số nào thay đổi bài toán; kết quả trả về là gì; có điều kiện nào khiến kết quả không hợp lệ. Tên một hàm không trả lời đủ các câu này. Chẳng hạn, `fit_transform` trên train vừa học vừa biến đổi, còn `transform` trên test chỉ dùng tham số đã học. Nếu gọi `fit_transform` cho cả hai, hai tập có thể nằm trong hai hệ tọa độ khác nhau.

Các mục dưới đây giải thích API dùng trong notebook. Tên tham số giữ nguyên tiếng Anh để tra tài liệu, phần diễn giải dùng tiếng Việt. Đối với một tham số chưa đề cập, cần xem tài liệu đúng phiên bản; không suy từ tên rằng hai thư viện dùng cùng quy ước. Đặc biệt, các giá trị mặc định như số lần khởi tạo k-means hoặc cách tính quantile có thể thay đổi theo phiên bản.

## NumPy: tạo mảng, shape và broadcasting

`np.array` tạo mảng; `np.arange` tạo dãy theo bước, `np.linspace` tạo số điểm xác định trong một khoảng. Cần chú ý dtype: mảng số nguyên không giữ phần thập phân khi gán một số thực. Trong notebook, `np.arange(12.,dtype=float).reshape(4,3)` tạo 12 giá trị thực, chia thành bốn hàng ba cột. `reshape` giữ số phần tử, không tự hiểu ngữ nghĩa cột. Nếu đổi sang (3,4), dữ liệu không còn cùng đơn vị quan sát ban đầu.

`shape` là bộ kích thước, `ndim` là số trục. Vector (n,) và ma trận cột (n,1) không giống nhau: cộng hai đối tượng này có thể sinh ma trận (n,n) theo broadcasting. Với y và prediction đều cần so từng đối tượng, hãy kiểm tra shape trước khi trừ. Một loss nhận y=(n,1), prediction=(n,) có thể chạy không lỗi nhưng tính sai toàn bộ n² cặp.

Trong `X[:,None,:]`, `None` thêm một trục độ dài1. Với X=(n,d), C=(k,d), hiệu với `C[None,:,:]` tạo (n,k,d). Bình phương và tổng theo trục2 tạo khoảng cách bình phương từ mỗi điểm tới từng tâm. `argmin(axis=1)` trả chỉ số tâm gần nhất. Không cần căn bậc hai vì phép căn đơn điệu, thứ tự khoảng cách không đổi. Tránh tạo toàn bộ tensor này nếu n,k,d quá lớn.

## NumPy: chỉ số, bản sao và phép kiểm tra

`X[mask]` chọn các hàng có mask True; độ dài mask phải khớp trục được chọn. `np.flatnonzero` trả vị trí khác 0 sau khi làm phẳng, hữu ích chuyển điều kiện ngày thành vị trí CV. `np.unique(...,return_counts=True)` cho các giá trị phân biệt và tần số. `np.bincount` chỉ nhận số nguyên không âm, vì vậy không đưa nhãn -1 của dữ liệu chưa gán vào phép tính đa số nếu chưa xử lý.

`np.allclose` dùng sai số tương đối và tuyệt đối; phù hợp kiểm tra đại số số thực. Với nhãn nguyên dùng `np.array_equal`, còn với cụm dùng ARI vì tên nhãn có thể hoán vị. Không nới tolerance tới mức che một sai số có hệ thống. Cũng không yêu cầu ma trận trị riêng có dấu giống hệt khi phương trình cho phép đổi dấu vector.

LAB-PYTHON dùng `.copy()` trước sửa một lát để bảo đảm mảng gốc không bị đổi. Một lỗi thường gặp trong tự cài thuật toán là `centers=X[:k]` rồi cập nhật in-place khiến chính dữ liệu X bị thay đổi. Nếu trung tâm ban đầu không cần chia sẻ bộ nhớ với X, sao chép tường minh. Chọn giải pháp theo ý định, không dựa may mắn vào việc một cách indexing hiện tại trả copy.

## NumPy: đại số tuyến tính và số thực

`np.linalg.lstsq(X,y,rcond=None)` trả nghiệm, residual summary, rank và singular values. Notebook lấy phần tử0 là hệ số. Không thay bằng tính `inv(X.T@X)@X.T@y` khi không có lý do; ma trận chuẩn có thể làm xấu điều kiện số. `np.linalg.eigh` dành cho ma trận đối xứng/Hermitian và trả trị riêng theo thứ tự tăng; phải đảo thứ tự khi lấy thành phần chính lớn nhất.

`np.linalg.svd(...,full_matrices=False)` tạo biểu diễn rút gọn theo min(n,d), thường đủ cho PCA. Kiểm tra $\sigma^2/(n-1)$ với explained variance cần dữ liệu đã center và cùng quy ước mẫu số. Với feature có phương sai0, scaler/thủ tục PCA phải xử lý phù hợp. Không tạo vector 0 rồi chia chuẩn để tính cosine.

Số thực có giới hạn: `np.exp` có thể overflow, tích nhiều xác suất có thể underflow, `np.log(0)` không hữu hạn. Log-likelihood và phép log-sum-exp giúp ổn định hơn nhân trực tiếp. LAB-MLP clip logit để sigmoid không overflow, thêm số nhỏ trong log để minh họa BCE an toàn. Các thủ thuật số này không bảo đảm đạo hàm đúng; gradient-check vẫn cần thiết.

## pandas: đọc, schema và kiểu dữ liệu

`pd.read_csv` mặc định lấy dòng đầu làm tên cột và suy kiểu từ nội dung. Kiểm tra `columns`, `dtypes`, `head`, tỷ lệ thiếu và cột có tên `Unnamed: 0`; cột cuối có thể là index được xuất trước đó, không là feature thật. Nếu một ID chứa số0 đầu, đọc thành chuỗi để không mất thông tin. Encoding sai có thể làm tên tiếng Việt khác dù hình thức nhìn gần giống.

`pd.to_datetime(...,format=...)` áp định dạng cụ thể. Trong dữ liệu nhà, chuỗi dạng YYYYMMDDTHHMMSS được parse rõ thay vì đoán. Chuyển ngày sai không nhất thiết tạo exception: ngày 03/04 có thể hợp lệ theo cả hai quy ước nhưng vào hai thời điểm khác. Hãy kiểm tra min/max, ngày thiếu và vài giá trị gốc cạnh giá trị parse.

`isna().sum()` đếm giá trị thiếu theo cột, không đếm giá trị 0 hay chuỗi rỗng tùy tiện thành thiếu. `duplicated()` xét toàn dòng mặc định; việc không có dòng trùng không chứng minh ID duy nhất. `nunique` thường bỏ NaN theo mặc định, cần hiểu khi kiểm tra khóa. Dùng `is_unique` cho khóa đơn và kiểm tra tổ hợp bằng `duplicated(subset=[...])` khi grain là khóa ghép.

## pandas: chọn hàng và căn chỉnh index

`.loc` chọn theo nhãn, `.iloc` chọn theo vị trí. Sau lọc hoặc sort, index có thể không còn 0..n-1. Nếu splitter trả vị trí, dùng `.iloc`; nếu mask Boolean có index theo cùng DataFrame, `.loc` giữ căn chỉnh. Trộn hai cách mà không hiểu index dễ ghép prediction với nhãn sai dù chiều dài bằng nhau.

Trong LAB-SPAM, sau bỏ trùng dùng `reset_index(drop=True)`, rồi splitter trả các vị trí. Khi tạo bảng lỗi, chuyển các cột sang `.values` cùng thứ tự test để không bị pandas tự align với index cũ. Nếu muốn giữ index nguồn để truy vết, lưu thành một cột riêng rồi kiểm tra join theo ID, không dựa vị trí ngầm qua nhiều lần sort.

Gán `df.loc[mask,'column']=value` cho thấy rõ ý định. `df[mask]['column']=value` có thể sửa một đối tượng trung gian và hành vi khác theo copy-on-write. Một warning không chỉ là thông báo cần tắt; hãy xem phép gán có thật sự tác động đến bảng mong muốn. Trước khi thay kiểu, kiểm tra các giá trị không parse được và quyết định xử lý có ghi nhận.

## pandas: nhóm, tổng hợp và tỷ trọng

`groupby(keys).agg(...)` trả một dòng mỗi nhóm. Named aggregation đặt tên kết quả tường minh, ví dụ n là số dòng, frequency là số Order ID distinct, monetary là tổng Sales. Ba đại lượng không thể thay nhau. `size` đếm hàng, `count` đếm giá trị không thiếu của cột, `nunique` đếm giá trị khác nhau; một bảng thiếu Order ID khiến các kết quả khác nhau.

`transform('sum')` trả tổng nhóm lặp lại trên từng dòng gốc. Trong profile đã nhóm theo Segment,Region, chia n cho `groupby('Segment').n.transform('sum')` tạo tỷ trọng các vùng trong từng Segment. Nếu group theo Region thay thế, câu hỏi trở thành tỷ trọng Segment trong từng vùng. Hãy viết mẫu số bằng lời trước khi code.

`unstack` đưa một cấp index thành cột, thường dùng sau groupby đa khóa. `pivot_table` có thể tự aggregate bằng mean mặc định; nếu muốn doanh thu phải chỉ định sum. `fill_value=0` trong bảng tổng hợp là quyết định về ô không quan sát, có thể hợp lý cho số giao dịch nhưng không cho mean của một nhóm không có dữ liệu. Không đưa 0 vào để biểu đồ trông đầy đủ nếu nó làm đổi nghĩa.

## pandas và SQLite: nối bảng đúng grain

`merge` có các kiểu inner/left/right/outer. Tham số `validate` kiểm tra cardinality theo ý định; `indicator=True` giúp xem nguồn từng hàng trong bước kiểm toán. Null keys trong pandas có quy tắc khớp cần kiểm tra, có thể khác trực giác SQL NULL. Khi key thiếu mang nghĩa không biết, không để hai nhóm không biết tự nối thành nhiều dòng mà không nhận ra.

`to_sql` ghi bảng từ DataFrame; dùng `index=False` để không thêm index như một cột dữ liệu. `read_sql_query` trả DataFrame kết quả. Kết nối SQLite `:memory:` tồn tại trong phiên, chạy lại cell tạo bảng cần kết nối mới hoặc quy tắc replace có chủ đích. Bản notebook tạo database mới cho mỗi lần chạy bài, không ghi vào hệ quản trị thật.

Câu SQL `SUM(Sales)` sau join đúng khóa phải bằng tổng trước join nếu không lọc dữ liệu. Assertion này không đủ chứng minh mọi dimension label đúng, nhưng bắt được lớp lỗi nhân/mất dòng. Khi thêm WHERE, thay bất biến bằng tổng của tập lọc tương ứng. Distinct counts cần tính đúng trên fact cuối, không cộng các distinct counts của các phần dữ liệu có giao nhau.

## SciPy: khoảng cách và kiểm định

`pdist(X)` trả mảng n(n-1)/2 khoảng cách cho một tập, `squareform` chuyển sang ma trận đối xứng, `cdist(X,Y)` trả (n,m). Thứ tự trục quyết định diễn giải. Hàm không tự scale feature, xử lý nominal hoặc chọn metric hợp lý cho bạn. Mahalanobis cần covariance nghịch đảo phù hợp và không nên ước lượng từ test khi mục tiêu là đánh giá điểm mới.

`stats.iqr` tính Q3-Q1 theo quy tắc quantile của phiên bản. `spearmanr` xử lý ranks và ties; kết quả statistic cần phân biệt với p-value. `ks_2samp` so hai mẫu một chiều; dùng nó trên feature train/test chỉ là một kiểm tra phân phối. Với dữ liệu phụ thuộc hoặc nhiều kiểm định, p-value cổ điển cần được diễn giải thận trọng.

`scipy.special.rel_entr(P,Q)` trả từng đóng góp p*log(p/q), dùng natural log; chia log(2) để chuyển sang bit như trong LAB-COPULA. Không lấy tên entropy mà quên base của logarithm khi so các con số. Quy ước 0log0 và trường hợp q=0 được thư viện xử lý, nhưng việc smoothing để tránh vô hạn là đổi mô hình xác suất cần ghi rõ.

## Matplotlib và Seaborn: đối tượng hình và trục

`plt.subplots(1,2,figsize=(10,3))` trả figure và hai axes. Cùng một figure chứa nhiều axes; truyền `ax` cho Seaborn/Display của sklearn để không tạo hình ngoài ý muốn. Figure size tính theo inch, dpi chi phối độ phân giải PNG. Với PDF vector, đường và chữ giữ sắc nét khi phóng lớn, còn raster bên trong vẫn giới hạn độ phân giải.

`histplot` phân phối dữ liệu theo bin; bin quá ít che cấu trúc, quá nhiều làm nhiễu. `boxplot` cho median, quartiles và whiskers theo quy ước, không tự phân biệt lỗi nhập liệu với cực trị hợp lệ. Scatter dùng alpha để thấy chồng điểm; nếu lấy mẫu, ghi cỡ mẫu và seed. Trục log chỉ chấp nhận miền phù hợp và cần nhãn rõ.

Hàm `figure` trong notebook gọi tight_layout, lưu PDF/PNG rồi show. Nếu font đồ thị không có tiếng Việt, thay font hoặc dùng nhãn tiếng Anh đã giải nghĩa trong caption; không chấp nhận ô vuông thiếu dấu. Các đồ thị hiện dùng nhãn ngắn tiếng Anh để ổn định, phần giải thích và caption tiếng Việt ở tài liệu. Màu nhãn cụm chỉ biểu thị category, không là thang đo từ tốt tới xấu.

## scikit-learn: estimator, Pipeline và ColumnTransformer

Estimator là đối tượng có trạng thái sau `fit`; các thuộc tính học thường có dấu gạch dưới cuối như `coef_`, `classes_`. Gọi `fit` lần nữa thường thay trạng thái cũ, trừ khi một API có chế độ incremental hoặc warm_start cụ thể. `clone` trong CV tạo estimator chưa fit từ cấu hình, vì vậy không mong mô hình ở ngoài vòng CV đã có hệ số sau `cross_val_score`.

Pipeline nối các bước; các bước giữa cần transform, bước cuối thường predict. Tham số bước dùng cú pháp `step__parameter`; trong `make_pipeline` tên bước được suy từ lớp, ví dụ `ridge__alpha`. Nếu đổi estimator nhưng giữ grid tên cũ, search sẽ báo không có tham số. Thay mô hình có thể đòi thay cả preprocessing, không chỉ tên classifier.

ColumnTransformer nhận các bộ (tên,bộ biến đổi,danh sách cột), ghép đầu ra theo thứ tự khai báo. Dữ liệu có thể trở thành sparse khi one-hot, và không phải mọi estimator nhận sparse. Dùng `get_feature_names_out` khi cần đối chiếu coefficient với cột sau encoding; không ghép coefficient với danh sách cột ban đầu khi số cột đã tăng. Unknown category được ignore tạo toàn0 cho nhóm mức đó, cần phân biệt với mức gốc bị drop trong cấu hình khác.

## Imputer, scaler và binning

`SimpleImputer(strategy='median')` học median từng cột quan sát trong train. Cột hoàn toàn thiếu có thể có hành vi theo tham số/phiên bản; cần kiểm tra output schema. Dữ liệu phân loại dùng mode không có nghĩa mode là giá trị thật của mọi dòng thiếu. Nếu mục tiêu suy luận, uncertainty do imputation cần phương pháp phù hợp hơn một bảng điền đơn.

`StandardScaler` dùng quy ước variance ddof=0 khi scale, không phải sample variance ddof=1 dùng trong bài thống kê. Vì vậy nếu kiểm tra `var(ddof=1)` sau scale, không kỳ vọng đúng1 tuyệt đối. Trừ trung bình sparse phá sparsity, nên dùng cấu hình không center hoặc biểu diễn phù hợp. Scale trong train và apply cùng tham số trên test, không chuẩn hóa test độc lập.

`KBinsDiscretizer` có strategy uniform, quantile và kmeans. Số bin yêu cầu có thể khác số bin hiệu lực nếu giá trị lặp hoặc biên suy biến. `encode='ordinal'` trả chỉ số bin, không tự làm chỉ số này thành khoảng cách có ý nghĩa. Notebook dùng uniform và in bin_edges_ để người học thấy phép chia thật, không chỉ một cột mã mới.

## Splitter, GridSearchCV và cross_val_score

`train_test_split` chia theo hàng được đưa vào, không tự biết nhóm khách hoặc thời gian. `stratify=y` giữ tỷ lệ lớp gần nhau nếu cỡ mẫu cho phép. StratifiedKFold có thể shuffle khi mục tiêu IID; shuffle không phù hợp chuỗi nếu phá thông tin tương lai. TimeSeriesSplit trả vị trí tăng dần, nhưng nhiều dòng cùng ngày cần split ở mức ngày như nghiên cứu nhà ở.

`GridSearchCV` fit một mô hình cho mỗi tổ hợp và fold; số lần fit bằng số tổ hợp nhân số fold, cộng refit tùy cấu hình. `best_score_` là score CV của cấu hình được chọn, không phải test score. Với neg_mean_absolute_error phải đổi dấu khi diễn giải MAE. `return_train_score` nếu bật có thể giúp phân tích quá khớp nhưng tăng thời gian.

`cross_val_score` trả một số mỗi fold; không trả mô hình cuối để triển khai. Nested CV bao một search ở bên trong estimator của outer loop, đánh giá cả cơ chế lựa chọn. Khi cung cấp custom splits, vị trí phải tương ứng chính X,y được truyền vào; nhầm index của toàn bảng với index sau lọc có thể gây lỗi hoặc đánh giá sai mà không thấy rõ.

## Metric và đối tượng Display

`f1_score` mặc định cho binary và positive label=1. Với multiclass phải chọn averaging phù hợp; nhãn mã hóa khác1 cần khai báo positive label theo ý nghĩa. `precision_score(...,zero_division=0)` đặt kết quả0 khi không có dự đoán dương, tránh warning nhưng không sửa mô hình không phát hiện lớp quan tâm. Báo số mẫu và confusion matrix để người đọc hiểu.

`roc_auc_score` và `average_precision_score` cần score/probability, không nên dùng nhãn đã threshold nếu muốn đánh giá khả năng xếp hạng. `classification_report` bao gồm support của lớp; support ở đây là số mẫu nhãn, khác support itemset của association mining. `ConfusionMatrixDisplay.from_predictions` dùng actual và predicted labels; đảo thứ tự sẽ đổi ý nghĩa FP/FN dù ma trận vẫn là một hình hợp lệ.

`PrecisionRecallDisplay.from_predictions` dựng đường cong từ cùng actual/score. Với class prevalence thấp, baseline precision là tỷ lệ dương, không mặc định0.5. Đồ thị AUC đẹp chưa quyết định threshold vận hành; chi phí sai và số cảnh báo review có thể quan trọng hơn diện tích tổng quát. Không so đường cong từ test sets khác nhau mà bỏ qua prevalence.

## TF-IDF, Naive Bayes và mô hình tuyến tính

`TfidfVectorizer(min_df=2,ngram_range=(1,2),sublinear_tf=True)` giữ từ hoặc cụm từ có mặt trong ít nhất hai văn bản train, dùng cả unigram và bigram, đồng thời giảm ảnh hưởng của việc lặp từ bằng log tần suất. Đầu ra là ma trận thưa, số cột bằng số mục trong từ vựng đã học. Test dùng từ vựng và IDF của train; từ mới bị bỏ qua không có nghĩa mô hình đã hiểu từ đó.

`MultinomialNB(alpha=1)` làm trơn xác suất điều kiện cho đặc trưng không âm. TF-IDF được dùng phổ biến trong thực hành, nhưng không còn là số đếm token nguyên theo mô hình sinh dữ liệu đơn giản. `BernoulliNB` mô hình hóa cả hiện diện và vắng mặt, có tham số binarize. `GaussianNB` nhận dữ liệu đặc theo giả định Gaussian trong từng lớp. Cần đọc `classes_` để biết cột nào của `predict_proba` ứng với lớp dương; không mặc định cột thứ hai luôn là nhãn quan tâm.

`LogisticRegression(C=...)` dùng C tỷ lệ nghịch với mức điều chuẩn theo cấu hình thư viện. `LinearSVC` trả điểm qua `decision_function`, không trực tiếp có `predict_proba`. `SGDClassifier(loss='log_loss')` có thể học tăng dần, nhưng bộ tối ưu và quy ước alpha khác bộ giải logistic. Khi thay phương pháp, cần kiểm tra hội tụ và đánh giá bằng cùng thiết kế CV.

## Cây, forest, boosting và MLP

`DecisionTreeClassifier(max_depth=...,min_samples_leaf=...)` giới hạn độ sâu và số mẫu tối thiểu ở lá. Không phải mọi max_depth lớn hơn đều xấu; lựa chọn dựa dữ liệu và validation. `export_text` in các điều kiện của cây đã fit, có thể truncate theo độ sâu; đọc một bản in bị cắt không có nghĩa đã thấy toàn mô hình.

`RandomForestClassifier` và `RandomForestRegressor` dùng `n_estimators` làm số cây; `min_samples_leaf` ảnh hưởng độ phức tạp và độ mượt của từng cây. Cấu hình `n_jobs=2` trong bài giá nhà giới hạn mức chạy song song, không phải lựa chọn thống kê tối ưu. `BaggingClassifier` học các mô hình cơ sở trên mẫu bootstrap; `AdaBoostClassifier` và `GradientBoostingClassifier` bổ sung mô hình tuần tự theo những quy tắc khác nhau. Cần hiểu cách cập nhật, thay vì chỉ xem chúng là tăng số cây.

`MLPClassifier(hidden_layer_sizes=(16,),solver='lbfgs',max_iter=3000)` có một lớp ẩn gồm 16 nút. `max_iter` giới hạn số vòng theo bộ giải, không luôn tương đương số lượt qua toàn bộ dữ liệu như trong vòng lặp NumPy. L-BFGS phù hợp ví dụ nhỏ nhưng không đại diện mọi cách huấn luyện mạng lớn. Nếu chưa hội tụ, cần xem cảnh báo, thang đo và cấu hình; chỉ tăng giới hạn lặp có thể không giải quyết nguyên nhân.

## PCA và các phương pháp phân cụm

`PCA(n_components=2)` học hai hướng trên dữ liệu được đưa vào. `explained_variance_ratio_` có mẫu số tổng variance cùng biểu diễn, nên so PCA có scale và không scale là so hai câu hỏi. `inverse_transform` tái tạo về không gian đầu vào PCA; nếu trước đó StandardScaler riêng, còn phải inverse scaler để về đơn vị gốc khi cần.

`KMeans(n_clusters=k,n_init=10,random_state=42)` chạy nhiều khởi tạo; khi truyền ma trận tâm cụ thể và n_init=1, bài tự cài và thư viện bắt đầu cùng tâm. `inertia_` là SSE theo khoảng cách Euclidean và không thay silhouette. `AgglomerativeClustering(linkage='ward')` có điều kiện metric riêng. `GaussianMixture` dùng fit_predict cho nhãn cứng nhưng còn responsibility qua predict_proba, BIC/AIC và convergence flag.

`DBSCAN` có eps, min_samples, metric và phương pháp tìm láng giềng; eps mang đơn vị của độ đo, ví dụ radian với haversine. `OPTICS` cho phép `min_cluster_size` là số lượng hoặc tỷ lệ theo quy tắc API, cần phân biệt hai cách dùng. `Birch` nén qua cây CF rồi có thể phân cụm tiếp các nhóm con. Mọi phương pháp đều phụ thuộc cách biểu diễn và đặc trưng đầu vào.

## mlxtend: giao dịch, frequent patterns và rules

`TransactionEncoder` học tập mặt hàng từ danh sách giỏ rồi tạo ma trận Boolean, mỗi cột là một mặt hàng. Trong bài bakery, set loại lần lặp của một mặt hàng trong cùng giỏ; hai giỏ giống nhau vẫn được giữ nếu là hai giao dịch thật. `apriori` và `fpgrowth` với `use_colnames=True` trả support cùng các tập mục kiểu frozenset. Giảm ngưỡng có thể làm số mẫu tăng rất mạnh, cần xét quy mô đầu ra và bộ nhớ.

`association_rules` cần bảng frequent itemsets chứa support cần thiết để tính các mẫu số. Nếu chỉ giữ maximal patterns rồi đưa vào như bảng đầy đủ, nhiều rules không tính được đúng. Với mlxtend 0.23.4, notebook truyền `num_itemsets=len(encoded)` rõ ràng. Kết quả antecedents/consequents là frozenset, chỉ chuyển thành chuỗi để hiển thị/xuất CSV, không làm mất cấu trúc trước khi cần kiểm tra tập con.

Khi so Apriori/FP-growth, ánh xạ itemset→support loại ảnh hưởng thứ tự dòng. So số hàng bằng nhau chưa đủ vì hai tập pattern khác nhau có thể cùng cỡ. Kiểm tra cả keys và giá trị support, rồi chọn một rule đếm lại nAB/nA/nB. Các assertion này bảo vệ đúng ý nghĩa bài toán hơn việc chỉ thấy code không có exception.

## NetworkX, nguồn dữ liệu và lưu kết quả

`nx.Graph` là đồ thị vô hướng đơn; gọi `add_edge` với cặp nút đã có sẽ cập nhật thuộc tính, không tạo thêm cạnh song song. Trong notebook, cạnh có sẵn được tăng weight, cạnh mới có weight bằng 1. Degree có khai báo weight sẽ cộng trọng số; không khai báo thì đếm số láng giềng. `greedy_modularity_communities` trả các tập nút theo mục tiêu modularity; cần biết thuật toán có dùng trọng số cạnh nào.

`Path` xử lý đường dẫn theo hệ điều hành; `/` ghép các thành phần đường dẫn trong ngữ cảnh này. `zipfile` đọc và giải nén ZIP; trước khi giải nén cần kiểm tra đường dẫn tuyệt đối đã phân giải vẫn nằm trong thư mục đích. `urllib.request` tải dữ liệu công khai tại phiên bản cố định; nếu lỗi mạng thì báo lỗi hoặc chuyển sang ZIP đã chỉ rõ. `json` ghi phiên bản và cấu hình để truy vết lần chạy.

Lưu CSV với index=False khi index không là một biến dữ liệu. Lưu hình trước khi đóng figure. Một mô hình serialize có thể phụ thuộc phiên bản và không nên load artifact không tin cậy; notebook này ưu tiên tái tạo từ code/dữ liệu thay vì yêu cầu tải một đối tượng thực thi bên ngoài. README và bảng kê dữ liệu giải thích nguồn, cấu trúc và giới hạn để người khác chạy lại có kiểm soát.

## Đọc một pipeline hoàn chỉnh

Ví dụ dưới dùng bộ Wine có sẵn trong scikit-learn để tập trung vào trình tự học. Tập kiểm tra được tách trước; imputer, scaler và logistic nằm chung pipeline nên mọi vòng CV đều học lại các tham số xử lý trên phần huấn luyện tương ứng. F1 dùng macro vì có ba lớp. Grid chỉ chọn C trên train; test dùng sau khi quy trình được cố định.

```python
from sklearn.datasets import load_wine
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import (
    train_test_split, StratifiedKFold, GridSearchCV,
)
from sklearn.metrics import f1_score

X, y = load_wine(return_X_y=True, as_frame=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)
pipe = make_pipeline(
    SimpleImputer(strategy="median"),
    StandardScaler(),
    LogisticRegression(max_iter=3000, random_state=42),
)
cv = StratifiedKFold(n_splits=4, shuffle=True, random_state=42)
search = GridSearchCV(
    pipe, {"logisticregression__C": [0.1, 1., 10.]},
    scoring="f1_macro", cv=cv, refit=True,
)
search.fit(X_train, y_train)
pred = search.predict(X_test)
assert len(pred) == len(y_test)
test_f1 = f1_score(y_test, pred, average="macro")
```

Đoạn mã có đủ import để chạy độc lập; bản tệp là `code/01_pipeline.py`. `load_wine(...,as_frame=True)` trả bảng và Series có nhãn; splitter giữ thứ tự cặp X,y. Khóa `logisticregression__C` trỏ vào tham số C của bước cuối. `search.fit` vừa lựa chọn bằng CV vừa refit cấu hình được chọn trên toàn train vì `refit=True`; `search.predict` áp dụng pipeline đã refit. `best_score_` là điểm CV đã dùng lựa chọn, còn `test_f1` là kết quả đánh giá cuối trên phần dữ liệu tách riêng. Không so hai số như hai thí nghiệm độc lập.

## Đếm support độc lập để kiểm tra kết quả thư viện

Ví dụ sau duyệt toàn bộ tập con của ba item nên dễ kiểm tra bằng mắt. Đây là phép đếm vét cạn làm đối chứng, **không phải** cài đặt Apriori có bước tỉa. Khi số item lớn, số tập con tăng theo hàm mũ; dùng thuật toán khai phá phù hợp thay vì mở rộng đoạn này trực tiếp.

```python
from itertools import combinations
import numpy as np

baskets = list(map(set, ["ABC", "AB", "AC", "BC", "ABC"]))
items = sorted(set().union(*baskets))
counts = {}
for size in range(1, len(items) + 1):
    for candidate in combinations(items, size):
        counts[candidate] = sum(set(candidate) <= t for t in baskets)
n = len(baskets)
s_a = counts[("A",)] / n
s_b = counts[("B",)] / n
s_ab = counts[("A", "B")] / n
confidence = s_ab / s_a
lift = confidence / s_b
assert np.isclose(lift, 0.9375)
```

Mỗi giỏ được đổi sang set để một item chỉ đếm một lần. Phép `set(candidate) <= t` kiểm tra tập con; tổng các Boolean cho số giao dịch chứa ứng viên. Chia cho đúng n của cơ sở gốc mới ra support. Dictionary dùng tuple làm khóa để giữ cấu trúc tập mục trước khi hiển thị. Assertion so lift với phép tính tay, giúp bắt nhầm mẫu số mà code chạy thành công vẫn không phát hiện.

## Đối chiếu DBSCAN với bảng lân cận

```python
import numpy as np
from sklearn.cluster import DBSCAN

points = np.array([0., .1, .2, .3, 1., 2., 2.1, 2.2])[:, None]
db = DBSCAN(eps=.11, min_samples=3).fit(points)
assert db.core_sample_indices_.tolist() == [1, 2, 6]
assert db.labels_.tolist() == [0, 0, 0, 0, -1, 1, 1, 1]
```

Ma trận points có tám hàng, một cột. `core_sample_indices_` trả **vị trí** của điểm lõi, không phải giá trị tọa độ; ba vị trí 1,2,6 tương ứng 0.1,0.2,2.1. Nhãn cụm 0 và 1 chỉ là tên; -1 là nhiễu. Nếu đổi thứ tự dữ liệu, tên cụm có thể đổi mà phân hoạch vẫn tương đương. Với ví dụ đã cố định thứ tự, assertion nhãn giúp đối chiếu trực tiếp bảng tính tay Chương 12.

# Bài ôn tập và lời giải theo hình thức đánh giá

Các câu dưới đây tự biên soạn để kiểm tra khả năng phân biệt khái niệm và lập luận. Chúng không phải dự đoán đề thi. Câu trắc nghiệm có một đáp án đúng; phần tự luận trình bày liên tục từ dữ kiện, công thức và phép tính đến kết luận.

## Trắc nghiệm: câu hỏi, đáp án và từng phương án

**Câu 1.** Đặc trưng nào phù hợp để dự báo đơn có bị hủy ngay lúc khách đặt đơn?

- **A.** Ngày hoàn tiền của đơn.
- **B.** Tổng giá trị giỏ đã biết lúc đặt đơn.
- **C.** Lý do hủy được nhập sau khi hủy.
- **D.** Số cuộc gọi khiếu nại sau giao hàng.

**Đáp án B.** Giá trị giỏ đã tồn tại tại thời điểm dự báo. A và C xuất hiện sau kết quả hủy nên làm lộ nhãn; D cũng dùng thông tin tương lai. Một cột có trong tệp lịch sử chưa đủ điều kiện để dùng cho dự báo tại thời điểm sớm hơn.

**Câu 2.** Khi roll-up doanh thu trung bình của hai cửa hàng có số giao dịch khác nhau, cần lưu gì để tính chính xác?

- **A.** Chỉ trung bình mỗi cửa hàng.
- **B.** Chỉ trung vị.
- **C.** Tổng doanh thu và số giao dịch.
- **D.** Chỉ doanh thu lớn nhất.

**Đáp án C.** Trung bình chung bằng tổng các tổng doanh thu chia tổng số giao dịch. A làm mất trọng số khi hai nhóm khác cỡ; B và D không đủ thông tin để khôi phục trung bình. AVG là độ đo đại số nhờ các thành phần SUM và COUNT.

**Câu 3.** Với Apriori, nếu tập AB không đủ support thì kết luận nào đúng ở cùng ngưỡng?

- **A.** Mọi tập chứa AB đều không đủ support.
- **B.** Mọi tập con của AB đều không đủ support.
- **C.** Luật A→B chắc chắn có confidence thấp.
- **D.** A và B độc lập.

**Đáp án A.** Một giao dịch chứa tập lớn hơn AB cũng phải chứa AB nên số đếm không tăng. B đảo sai chiều tính chất; C không suy được vì confidence còn phụ thuộc số đếm A; D không được xác định chỉ từ việc vượt hay không vượt một ngưỡng support.

**Câu 4.** Hai lần PCA cho vector thành phần chính trái dấu nhau nhưng điểm chiếu cũng đổi dấu tương ứng. Nhận định nào đúng?

- **A.** Lần sau chắc chắn sai.
- **B.** Phải giữ dấu dương của mọi hệ số.
- **C.** Hai lần dùng số thành phần khác nhau.
- **D.** Không gian chiếu và tái tạo có thể hoàn toàn giống nhau.

**Đáp án D.** Thay v bằng -v và z bằng -z giữ tích zv không đổi. A và B bỏ qua tính không duy nhất của dấu vector riêng; C không suy ra từ dấu. Kiểm tra nên dựa trên không gian chiếu, phương sai và phép tái tạo.

**Câu 5.** Mô hình luôn đoán âm trên 1.000 mẫu có 10 dương cho kết quả nào?

- **A.** Recall 99%.
- **B.** Accuracy 99%, recall 0.
- **C.** F1 99%.
- **D.** Precision chắc chắn bằng 1.

**Đáp án B.** Có 990 TN và 10 FN, không có TP nên accuracy=0.99 và recall=0. A nhầm tỷ lệ phân loại đúng với tỷ lệ phát hiện dương; C sai vì không có TP; D sai vì không có dự đoán dương, mẫu số precision bằng 0 và cần quy ước báo cáo.

**Câu 6.** Trong DBSCAN với lân cận tính cả chính điểm xét, một điểm không lõi nhưng thuộc lân cận của điểm lõi là gì?

- **A.** Luôn là nhiễu.
- **B.** Tâm cụm.
- **C.** Điểm biên.
- **D.** Support vector.

**Đáp án C.** Đây là định nghĩa điểm biên. A sai vì điểm có thể được gán vào cụm; B là khái niệm đại diện trong phương pháp khác, DBSCAN không cần một tâm; D thuộc SVM. Min_samples phải được hiểu nhất quán với quy tắc đếm lân cận của bài.

**Câu 7.** Responsibility trong GMM biểu thị gì?

- **A.** Xác suất hậu nghiệm thuộc thành phần theo mô hình.
- **B.** Mức giảm SSE khi gộp hai cụm.
- **C.** Khoảng cách tới tâm gần nhất.
- **D.** Xác suất đã được xác nhận về một phân khúc kinh doanh thật.

**Đáp án A.** Responsibility được tính từ tiên nghiệm thành phần và mật độ theo Bayes. B là tiêu chí liên quan Ward; C có thể giúp tạo responsibility nhưng không phải chính đại lượng đó; D vượt quá ý nghĩa của mô hình, vì thành phần Gaussian chưa tự trở thành nhãn kinh doanh đã kiểm chứng.

**Câu 8.** Fit TF-IDF trên cả train và test rồi chỉ fit bộ phân loại trên train gây vấn đề nào?

- **A.** Không có vấn đề vì TF-IDF không dùng y.
- **B.** Chỉ làm code chậm.
- **C.** Làm mọi từ có IDF bằng 1.
- **D.** Vocabulary và IDF đã nhìn phân phối test, tạo rò rỉ thông tin.

**Đáp án D.** Các tham số biểu diễn cũng phải được học trong train. A sai vì rò rỉ không nhất thiết dùng nhãn; B bỏ qua ảnh hưởng đến đánh giá; C không đúng công thức IDF. Pipeline phải chứa cả vectorizer và classifier khi CV.

## Tự luận 1: khai phá luật có đủ bước

**Đề bài.** Có sáu giỏ AB, AB, AC, BC, ABC, C. Dùng ngưỡng support 1/3 và confidence 0.7. Tìm các tập thường xuyên bằng Apriori; tính support, confidence và lift của A→B; nêu ý nghĩa.

**Lời giải.** Số giao dịch là n=6 nên ngưỡng đếm bằng $\lceil6/3\rceil=2$. Đếm mức một cho A=4, B=4, C=4, vì vậy cả ba tập đơn đều phổ biến. Nối chúng tạo C2 gồm AB, AC, BC; các số đếm lần lượt là 3,2,2 nên L2 chứa đủ ba cặp. Ứng viên ABC có mọi tập con hai mục trong L2 nên chưa bị tỉa ở bước kiểm tra tập con. Tuy nhiên ABC chỉ xuất hiện một giỏ, dưới ngưỡng đếm 2, nên L3 rỗng và thuật toán dừng.

Với luật A→B, $s(AB)=3/6=1/2$, $s(A)=s(B)=4/6=2/3$. Do đó confidence bằng $(1/2)/(2/3)=3/4=0.75$, vượt ngưỡng 0.7; lift bằng $(3/4)/(2/3)=9/8=1.125$. Luật đạt cả hai ngưỡng. Trong mẫu này, 75% giỏ có A cũng có B, cao hơn tỷ lệ B chung là khoảng 66.67%; lift diễn đạt mức cao hơn tương đối 12.5% so tỷ lệ nền. Nó không cho biết doanh thu sẽ tăng 12.5%, cũng không chứng minh mua A gây ra mua B. Với sáu giỏ, cần kiểm chứng trên dữ liệu đủ lớn trước ứng dụng.

## Tự luận 2: chọn phép chia cây và đánh giá đúng phạm vi

**Đề bài.** Một nút có sáu mẫu gồm bốn dương, hai âm. Phép chia tạo nút trái gồm ba dương, nút phải gồm một dương và hai âm. Tính entropy, information gain, mức giảm Gini và giải thích liệu phép chia này đủ để khẳng định mô hình dự báo tốt hay chưa.

**Lời giải.** Entropy ở nút cha là $H_0=-(4/6)\log_2(4/6)-(2/6)\log_2(2/6)\approx0.918296$ bit. Nút trái thuần nên entropy bằng 0. Nút phải có tỷ lệ (1/3,2/3) nên entropy bằng 0.918296 bit. Mỗi nút có ba mẫu, do đó entropy sau chia là $(3/6)0+(3/6)0.918296=0.459148$. Information gain bằng $0.918296-0.459148=0.459148$ bit.

Gini cha là $1-(2/3)^2-(1/3)^2=4/9$. Gini trái bằng 0 và Gini phải bằng 4/9, nên Gini có trọng số sau chia bằng 2/9. Mức giảm Gini vì vậy bằng 2/9≈0.222222. Cả hai tiêu chí đều cho thấy phép chia làm lớp thuần hơn trên sáu mẫu tại nút.

Kết quả này chỉ đánh giá độ cải thiện cục bộ trên dữ liệu đang dùng xây cây. Muốn khẳng định chất lượng dự báo cần kiểm tra xem thuộc tính chia có sẵn lúc dự báo, có làm lộ nhãn hay chỉ ghi nhớ ID không; sau đó chọn độ sâu/pruning trên tập thẩm định và đánh giá pipeline trên dữ liệu chưa dùng lựa chọn. Mức giảm impurity dương chưa đủ thay thế các bước đó.

## Tự luận 3: sửa một quy trình dự báo có rò rỉ

**Đề bài.** Nhóm nghiên cứu dự báo giá nhà. Họ tạo price_per_area từ giá giao dịch, điền thiếu và scale trên toàn bảng, chia random các lần bán của cùng căn, thử nhiều mô hình rồi chọn mô hình có MAE test nhỏ nhất. Hãy phân tích và viết lại thiết kế phù hợp cho mục tiêu dự báo giao dịch tương lai.

**Lời giải.** Biến price_per_area chứa trực tiếp mục tiêu price nên không có sẵn khi cần dự báo giá chưa biết; phải loại khỏi bộ đặc trưng. Điền thiếu và chuẩn hóa toàn bảng làm tham số xử lý nhìn phân phối của tập kiểm tra. Chia random còn cho phép lịch sử và tương lai của cùng căn nằm ở cả hai phía, trong khi câu hỏi nghiên cứu là dự báo giao dịch về sau. Cuối cùng, dùng MAE test để chọn mô hình biến test thành tập thẩm định và làm kết quả báo cáo lạc quan.

Thiết kế mới bắt đầu bằng đơn vị quan sát là một giao dịch và ngày dự báo cụ thể. Chỉ dùng thuộc tính cùng lịch sử đã biết trước ngày đó. Sắp theo thời gian và giữ một giai đoạn cuối làm test. Nếu mục tiêu bổ sung là dự báo căn chưa từng thấy, phải thiết kế tách nhóm mã căn hoặc báo riêng chất lượng trên nhóm này; nếu cho phép dùng lịch sử cùng căn, chỉ sử dụng quá khứ đã được quan sát và công bố điều kiện đó. Không tự xóa giao dịch lặp nếu điều này làm đổi quần thể mà không giải thích.

Trên phần train, tạo pipeline điền thiếu, mã hóa, scale khi mô hình cần và estimator; dùng các phần thẩm định tiến về phía trước để chọn siêu tham số theo MAE. So với baseline trung vị học từ train, rồi fit cấu hình được chọn trên toàn train. Test cuối chỉ dùng để đánh giá một quy trình đã cố định, đồng thời báo MAE, RMSE, cỡ mẫu, đơn vị tiền và lỗi theo nhóm giá/vùng. Kết luận phải giới hạn ở giai đoạn, khu vực và loại giao dịch có dữ liệu; dữ liệu nhà đã bán chưa tự đại diện toàn bộ nhà trên thị trường.

## Kiểm tra nhanh theo slide giới thiệu

Bốn câu sau diễn đạt lại các điểm kiểm tra ở S01 trang 40. Chúng bổ sung việc đối chiếu trực tiếp với slide, cùng quy ước một đáp án đúng.

**Câu 9.** Tác vụ nào thể hiện việc khám phá mẫu?

- **A.** Đếm số đơn của hôm qua.
- **B.** Tìm các tổ hợp mặt hàng tiềm ẩn chưa được liệt kê trước.
- **C.** Liệt kê khách vượt một ngưỡng chi tiêu đã định.
- **D.** In báo cáo tháng từ một khối dữ liệu.

**Đáp án B.** Thuật toán tìm trong không gian tổ hợp để phát hiện mẫu. A là đếm theo điều kiện sẵn, C là lọc/truy xuất, D là báo cáo/tổng hợp đã xác định. Một sản phẩm phần mềm có thể làm cả bốn; câu hỏi phân biệt tác vụ đang thực hiện.

**Câu 10.** Trong mô tả quy trình KDD của slide, nhóm công việc nào thường chiếm nhiều công sức chuẩn bị?

- **A.** Chỉ chọn tên thuật toán.
- **B.** Chỉ gọi lệnh fit.
- **C.** Làm sạch, tích hợp và biến đổi dữ liệu.
- **D.** Chỉ trình bày kết quả cuối.

**Đáp án C.** Đây là nhóm công việc chuẩn bị mà slide nhấn mạnh. A và B chỉ là một phần thiết kế/mô hình hóa; D là khâu trình bày. Nhận định không đưa ra một tỷ lệ thời gian cố định đúng cho mọi dự án, cũng không làm các khâu còn lại kém quan trọng.

**Câu 11.** Một luật có confidence=0.90 trong khi vế phải xuất hiện trong 92% giỏ. Kết luận nào phù hợp?

- **A.** Luật chắc chắn làm tăng doanh thu nên cần áp dụng ngay.
- **B.** Lift nhỏ hơn 1, nên confidence này không cao hơn tỷ lệ nền.
- **C.** Support luật bắt buộc bằng 0.90.
- **D.** Confidence không thể lớn hơn tỷ lệ vế phải.

**Đáp án B.** Lift bằng $0.90/0.92\approx0.978261<1$. A suy tác động nghiệp vụ khi chưa có bằng chứng; C nhầm xác suất có điều kiện với support; D sai vì confidence có thể lớn hơn tỷ lệ nền trong một nhóm phù hợp. Ở luật đang xét, confidence hơi thấp hơn tỷ lệ vế phải, không chứng minh quan hệ nhân quả âm.

**Câu 12.** Phân biệt nào đúng giữa hai tác vụ học thông dụng?

- **A.** Phân cụm là có giám sát, phân loại là không giám sát.
- **B.** Cả hai đều có giám sát vì đều dùng dữ liệu.
- **C.** Phân loại thông thường học từ nhãn; phân cụm cơ bản tìm nhóm chưa được gán nhãn trước.
- **D.** Chúng chỉ khác cỡ dữ liệu.

**Đáp án C.** Nhãn và mục tiêu học tạo khác biệt cốt lõi trong so sánh này. A đảo hai vai trò, B nhầm có dữ liệu với có nhãn, D bỏ qua dạng đầu ra và nhiệm vụ. Các biến thể bán giám sát/có ràng buộc vẫn cần mô tả riêng.

## Vận dụng các câu hỏi mở trong slide

Với yêu cầu ghép câu hỏi ở S01 trang 32, nhóm tỉnh có cơ cấu tiêu dùng giống nhau là phân cụm; dự báo người vay vỡ nợ là phân loại khi có nhãn; so khách rời đi và ở lại là so sánh lớp; chọn hóa đơn cần kiểm tra có thể là phát hiện ngoại lệ hoặc phân loại nếu có nhãn xác minh. Câu hỏi khách mua gì trong hai tuần sau đăng ký cần quy định thứ tự và cửa sổ quan sát: mô tả hành trình có thể dùng mẫu tuần tự, còn dự báo mặt hàng sắp mua cần thiết kế bài toán dự đoán. Cách diễn đạt câu hỏi chưa đủ thay thế định nghĩa dữ liệu.

Một thiết kế KDD cho rời bỏ dịch vụ bắt đầu bằng tập khách đủ lịch sử tại ngày chốt và một định nghĩa như không quay lại trong 30 ngày sau đó. Dữ liệu cần mã khách ổn định, thời điểm giao dịch và lịch quan sát; phải làm sạch mã, thời gian và các bản ghi trùng thật. Các đặc trưng chỉ được tổng hợp đến ngày chốt, nhãn tạo từ cửa sổ sau đó, rồi chia các mốc theo thời gian. Học baseline và mô hình trong train, chọn ngưỡng trên validation, đánh giá ở giai đoạn sau với chỉ số phù hợp chi phí. Kết luận giới hạn ở những khách có thể quan sát đủ thời gian; thiếu giao dịch không được tự hiểu là chắc chắn rời bỏ nếu hệ thống không ghi nhận mọi kênh.

# Bản đồ ôn tập, thuật ngữ và đối chiếu nguồn

## Chọn phương pháp từ câu hỏi

|Mục tiêu|Điểm khởi đầu|Nội dung cần đọc cùng|
|---|---|---|
|Mô tả nhóm và tổng hợp|Thống kê, AOI, SQL/OLAP|Đơn vị quan sát, mẫu số, grain và tính cộng được|
|Tìm mặt hàng đi cùng|Apriori, FP-growth, Eclat|Support, confidence, lift; kiểm chứng luật và quy mô đầu ra|
|Dự đoán nhãn bảng|Dummy, logistic, cây, forest|Nguồn nhãn, thời điểm đặc trưng, CV và chi phí lỗi|
|Phân loại văn bản|TF-IDF với NB/mô hình tuyến tính|Tách từ, trùng văn bản, từ vựng và hiệu chuẩn|
|Dự đoán số|Baseline hằng, OLS/Ridge, cây|Đơn vị y, phần dư, điều chuẩn và ngoại suy|
|Nhóm cụm gọn|k-means/k-medoids|Chuẩn hóa, k, khởi tạo và độ ổn định|
|Nhóm theo kết nối/mật độ|Phân cấp, DBSCAN/OPTICS|Linkage, eps, nhiễu và mật độ khác nhau|
|Nhóm mềm hoặc không gian con|GMM, fuzzy, CLIQUE|Giả định phân phối, membership, độ phân giải và số chiều|
|Cảnh báo khác thường|IQR, LOF, Isolation Forest|Bối cảnh, ngưỡng, nhãn xác minh và chi phí kiểm tra|
|Dữ liệu có thứ tự|Lag/baseline thời gian, PrefixSpan|Horizon, gap, ngày thiếu và rò rỉ tương lai|

Không có phương pháp tốt nhất độc lập với dữ liệu và tiêu chí. Hãy chọn baseline đủ đơn giản để phát hiện lỗi thiết kế, rồi chỉ tăng độ phức tạp khi có bằng chứng thẩm định phù hợp.

## Thuật ngữ cần dùng nhất quán

**Parameter** là tham số học được khi fit, chẳng hạn hệ số hồi quy; **hyperparameter** là siêu tham số do quy trình lựa chọn quyết định, chẳng hạn độ sâu cây. **Fit** học trạng thái từ dữ liệu; **transform** áp dụng phép đổi biểu diễn đã xác định; **predict** trả dự đoán. Một thao tác không dùng nhãn vẫn có thể làm lộ thông tin nếu học từ test.

**Accuracy** là tỷ lệ phân loại đúng toàn bộ; **precision** là tỷ lệ dương thật trong các dự đoán dương; **recall/sensitivity** là tỷ lệ phát hiện trong các dương thật. **Coverage** của một luật là lượng đối tượng thỏa điều kiện, phải chỉ rõ dùng số đếm hay tỷ lệ. **Support** trong luật kết hợp là tỷ lệ/số giỏ chứa tập mục; `support` trong báo cáo phân loại lại là số mẫu nhãn thật. **Confidence** của luật là tỷ lệ có điều kiện thực nghiệm, khác khoảng tin cậy thống kê.

**Centroid** là tâm trung bình; **medoid** là một quan sát đại diện; **component** là thành phần của mô hình hỗn hợp. **Responsibility** có ý nghĩa xác suất hậu nghiệm trong GMM; **fuzzy membership** là mức thuộc theo mục tiêu fuzzy. **Noise** của DBSCAN là nhãn chưa được gán vào cụm theo tham số đã chọn, không tự đồng nghĩa dữ liệu sai.

**Discrimination** khi đánh giá mô hình chỉ khả năng phân biệt/xếp hạng; khi so sánh lớp trong khai phá mô tả lại chỉ việc tìm đặc trưng khác nhau giữa lớp. **Calibration** là độ phù hợp giữa xác suất dự báo và tần suất quan sát. **Data drift** nói về biến đổi phân phối; **causality** là quan hệ nhân quả và đòi thiết kế/giả định nhận diện riêng.

## Cách đối chiếu với bản đầy đủ và notebook

Bản này giữ 35 nhóm nội dung tổng quát của tài liệu 109 trang và bổ sung các mục thiếu sau khi đối chiếu trực tiếp với slide/giáo trình. Những phần được dẫn sang bản đầy đủ hoặc notebook là mã của 33 LAB, các bảng/hình thực nghiệm dài và ba đề thi mẫu cũ. Các bài tính trong bản này được chọn để đọc độc lập; Chương 18 có thêm bộ câu hỏi và lời giải theo hình thức đánh giá.

Các phương pháp lịch sử như MultiWay, Star-Cubing, CHAMELEON, STING, CLIQUE, CBA, CMAR và CPAR được trình bày về mục tiêu, cơ chế và giới hạn. Mức bao phủ này không có nghĩa notebook đã cài mọi thuật toán gốc. Khi cần mã đầy đủ, tìm LAB theo `coverage.csv` và chạy notebook tổng hợp; khi cần chứng minh hoặc chi tiết của biến thể, đọc tiếp đúng chương trong sách nguồn.

Bảng sau dùng số chương của bản này. S01 là slide giới thiệu bổ sung; S02 là đề cương; S03–S07 là các slide Chương 1–5; S08 là sách Han, Kamber và Pei. Các vị trí trang là **trang PDF**, giữ cùng quy ước với bản đầy đủ. Dòng nguồn có nhiều khoảng trang được giữ nguyên trong tệp CSV đi kèm.

## Kết quả đối chiếu và cách hiểu mức đầy đủ

Lần rà soát này sử dụng toàn bộ sáu tệp slide, tổng cộng 276 trang PDF, đề cương S02 và mục lục 13 chương nội dung của sách S08. Tệp `slide_page_audit.csv` ánh xạ từng trang slide; `book_section_audit.csv` đối chiếu 70 mục lý thuyết chính của giáo trình; `syllabus_audit.csv` đối chiếu 12 nhóm yêu cầu học phần. Ma trận 35 nhóm phía sau tiếp tục là bản tra nhanh, không phải bằng chứng duy nhất về độ bao phủ.

Nội dung trọng tâm được trình bày bằng định nghĩa, cơ chế, công thức, điều kiện và các ví dụ tính tay có kiểm tra. Các phương pháp nâng cao hoặc lịch sử được ghi rõ mức nguyên lý/tổng quan, cùng hướng mở rộng; không đồng nghĩa tái hiện mọi chứng minh, mọi ví dụ và mọi bài tập trong sách 740 trang. Trang bìa, tham khảo, biểu mẫu hành chính và hướng dẫn nộp bài của nguồn được phân biệt với kiến thức cần ôn. Giữ ranh giới này giúp bản tổng ôn có thể kiểm tra phạm vi mà vẫn gọn hơn toàn bộ tài liệu gốc.

## Các cách diễn đạt trong nguồn cần đọc có điều kiện

- **Thiếu dưới 5% thì xóa, trên 50% thì bỏ cột:** đó là quy tắc minh họa trong slide, không bảo đảm không thiên lệch. Quyết định phải xét cơ chế thiếu, mục tiêu và thông tin còn lại.
- **Winsorize/log để làm kiểm định chuẩn đẹp hơn:** phép đổi phải có lý do theo đại lượng và mô hình; không sửa dữ liệu chỉ để đạt p-value mong muốn. Mô hình dự đoán cũng không luôn yêu cầu từng cột đầu vào phân phối chuẩn.
- **Naive Bayes giả định các thuộc tính độc lập:** điều kiện cần nêu là độc lập khi biết lớp. Tương quan giữa các cột trong toàn bảng không tự bác bỏ đúng giả định này.
- **F1 là tốt nhất khi mất cân bằng:** không có chỉ số tốt nhất chung. F1 bỏ qua TN, phụ thuộc lớp dương và ngưỡng; các chi phí hoặc ngân sách khác có thể cần mục tiêu khác.
- **Kurtosis chỉ đo độ nhọn, entropy cao là cạnh tranh hoàn hảo:** hai cách nói này bỏ điều kiện. Kurtosis liên quan moment bậc bốn/đuôi; entropy chỉ tóm tắt phân bố thị phần, không xác nhận cấu trúc cạnh tranh.
- **Phân cụm lưới không phụ thuộc n, khoảng cách gần/xa bằng nhau ở chiều cao:** cần tính cả chi phí đưa n điểm vào lưới; tập trung khoảng cách phụ thuộc phân phối, số chiều và độ đo, không có nghĩa mọi khoảng cách bằng nhau tuyệt đối.
- **DBSCAN loại bỏ hoàn toàn nhiễu, ngoại lệ luôn là dữ liệu đúng:** thuật toán gắn nhãn theo cấu trúc và tham số, không xác minh sự thật hoặc tự xóa dữ liệu. Một quan sát bất thường có thể là lỗi, sự kiện hiếm hợp lệ hoặc thay đổi quá trình.
- **Đa thức là phi tuyến, wavelet luôn mất dữ liệu, kho đã nạp không thể sửa:** phải phân biệt phi tuyến theo x với theo tham số; giữ toàn bộ hệ số wavelet có thể khả nghịch; kho có thể sửa theo quy trình quản trị dù không được cập nhật như OLTP thông thường.

Khi làm bài theo slide, ghi rõ quy ước trước phép tính và diễn giải bằng phát biểu có điều kiện. Với câu trắc nghiệm cần chọn phương án đúng nhất theo dữ kiện, rồi giải thích vì sao các lựa chọn khác không phù hợp; với tự luận cần nêu dữ kiện, mô hình/công thức, bước tính, kết quả và giới hạn kết luận.
