# Cách học, nguồn và bản đồ nội dung

## Từ một kết quả chạy được đến một kết luận đúng

Tài liệu này dành cho người học muốn hiểu vì sao một phương pháp hoạt động, tự tính được ví dụ nhỏ và viết được một quy trình phân tích có thể kiểm tra lại. Một con số độ chính xác phân loại cao không chứng minh dữ liệu đúng, câu hỏi đúng hoặc mô hình có ích. Trước mỗi bài, hãy viết ba câu: một dòng dữ liệu biểu diễn đối tượng gì; tại thời điểm dự đoán ta biết những biến nào; sai lầm nào gây thiệt hại. Ba câu này quyết định cách chia tập, chọn phép đo và đọc kết quả.

Học theo ba lượt. Lượt thứ nhất đọc trực giác và ví dụ tính tay, chưa cần nhớ API. Lượt thứ hai mở notebook, chạy bài có mã tương ứng và giải thích từng biến trung gian. Lượt thứ ba thay đúng một giả định hoặc tham số, dự đoán kết quả trước khi chạy, rồi so sánh. Nếu không giải thích được sự thay đổi, quay lại định nghĩa và đơn vị đo thay vì thử thêm mô hình.

Ký hiệu chung: $n$ là số đối tượng, $d$ là số đặc trưng, $X\in\mathbb{R}^{n\times d}$ có mỗi hàng là một đối tượng; $y_i$ là nhãn hoặc giá trị mục tiêu; $k$ là số cụm hoặc số láng giềng tùy bài, phải đọc theo ngữ cảnh. $\hat y_i$ là dự đoán. Tập tập huấn luyện dùng học tham số, tập thẩm định dùng lựa chọn quy trình, tập kiểm tra dùng đánh giá cuối. Một quan sát có thể là dòng hàng, giỏ hàng, khách hàng, căn nhà hoặc thời điểm; các đơn vị này không hoán đổi.

## Nguồn, phiên bản và phạm vi

Nền lý thuyết lấy từ Han, Kamber và Pei, *Data Mining: Concepts and Techniques*, third edition [@han], đối chiếu đề cương BMA4002 và hai nguồn slide Chương 1 cùng các slide Chương 2-5 [@syllabus; @slides; @intro]. Chương của đề cương không tương ứng một-một với chương của bộ slide. Vì vậy tài liệu tổ chức theo quan hệ kiến thức, kèm ma trận bao phủ để tra ngược. Các thuật toán được tự diễn giải và ví dụ tự xây dựng, không phải bản dịch toàn bộ sách.

Tệp sách mang tên 2011, trang copyright của bản PDF ghi ©2012, trong khi đề cương ghi 2023 cho third edition. Tài liệu ghi rõ bản third edition đang dùng, tham chiếu copyright 2012 của chính bản cung cấp; không diễn giải khác biệt này thành một ấn bản mới. Trang PDF của sách lệch số trang in: Chương 1 bắt đầu ở trang PDF 38, trang in 1. Khi ghi vị trí trong ma trận, dùng trang PDF để tránh nhầm.

Thực hành dựa trên bản dữ liệu cố định repository của Di Wu và cộng sự tại commit `3104f0c26666586356e4dbb5943be734c251c5c6` [@wu]. README công bố CC BY-NC-SA 4.0. Nguồn thu thập ban đầu và quyền sử dụng từng bộ dữ liệu chưa được xác minh độc lập; dùng chúng cho học tập, không suy ra tính đại diện của thị trường. Các bộ dữ liệu đối chiếu wine/digits lấy từ scikit-learn; ví dụ XOR, Bayes, copula, fairness và chuỗi sinh học nhỏ được gắn nhãn là dữ liệu tạo để học.

Phần thực nghiệm gồm các bài có mã LAB. Các trang hướng dẫn API sử dụng tài liệu chính thức [@sklearn; @pandas; @numpy; @mlxtend]. Vì tài liệu web stable thay đổi, môi trường đã thử được ghi riêng; không suy ra phiên bản chạy từ số phiên bản hiện tại trên website. Các mở rộng như copula, nested CV, calibration, drift và giải thích mô hình được phân biệt với mô tả trong sách năm 2012.

## Bản đồ học tập và chuẩn đầu ra

CLO1 tương ứng khả năng giải thích khái niệm và quy trình; CLO2 là vận dụng thuật toán; CLO3 là sử dụng công cụ; CLO4 là đánh giá và lựa chọn; CLO5 là làm dự án, báo cáo và phối hợp. Đây là ánh xạ phục vụ ôn tập, không thay thế đánh giá chính thức của giảng viên. Đọc phần KDD trước; tiếp theo thống kê và Python; rồi tiền xử lý và kho dữ liệu. Luật kết hợp, phân loại, hồi quy và phân cụm có thể học theo thứ tự phù hợp sau các nền tảng đó. Đánh giá phải học cùng mô hình, không để đến cuối mới bổ sung.

Mỗi phần thực hành có giải thích dữ liệu, code đầy đủ, output đã chạy trong notebook và giới hạn suy luận. Bảng kết quả trong phần nghiên cứu tình huống được lấy tự động từ output, tránh nhập tay một bộ số khác. Các biến thể lịch sử quy mô lớn như Star-Cubing, CHAMELEON, STING và CLIQUE được giải thích nguyên lý và so sánh với minh họa nhỏ, không gán tên thuật toán gốc cho mô phỏng chưa đủ các bước.

# Bản chất khai phá dữ liệu và cách đặt bài toán

## KDD, khai phá và giá trị của mẫu

Khai phá dữ liệu tìm cấu trúc hoặc mô hình có ích từ dữ liệu. Trong quy trình khám phá tri thức (knowledge discovery in databases, KDD), khai phá là một bước cùng với làm sạch, tích hợp, lựa chọn, biến đổi, đánh giá và biểu diễn tri thức [@han]. Thực tế có thể dùng tên “data mining” cho cả quy trình; khi viết báo cáo cần nói rõ nghĩa. KDD là quá trình lặp: kết quả đánh giá có thể buộc quay lại định nghĩa nhãn hoặc đơn vị quan sát.

Giả sử cửa hàng hỏi tổng doanh thu tháng trước. Đây là một phép tổng hợp có định nghĩa sẵn. Nếu hỏi những tổ hợp mặt hàng hay được mua cùng, thuật toán tìm trong không gian tập mục. Nếu hỏi dự báo khách có quay lại tuần sau, phải định nghĩa tuần, khách đang hoạt động, thời điểm tính đặc trưng và tiêu chuẩn nhãn. Không có nhãn “quay lại” tự nhiên nếu dữ liệu chỉ chứa những người đã mua; thiếu người không quay lại tạo thiên lệch chọn mẫu.

Một mẫu thú vị cần xét tính mới, độ tin cậy, tính hữu dụng và khả năng hành động, không chỉ ý nghĩa thống kê. Luật “hầu hết khách mua sản phẩm phổ biến” có thể confidence cao nhưng không mới. Một điểm bất thường có thể là lỗi nhập liệu, sự kiện hiếm hợp lệ hoặc thay đổi nghiệp vụ. Không có thuật toán nào tự biến tính bất thường thành bằng chứng gian lận. Những câu chuyện bán lẻ phổ biến trong slide chỉ nên dùng làm minh họa khi chưa có nguồn kiểm chứng tình huống.

## CRISP-DM và hợp đồng phân tích

CRISP-DM gồm hiểu kinh doanh, hiểu dữ liệu, chuẩn bị, mô hình hóa, đánh giá và triển khai. So với KDD, nó nhấn mạnh bài toán kinh doanh và vòng đời sử dụng. Ví dụ spam: đầu vào là nội dung tin nhắn mới, đầu ra là nhãn/điểm đánh giá spam, độ trễ cần thấp, lỗi chặn nhầm tin quan trọng có chi phí khác bỏ sót quảng cáo. Độ chính xác phân loại 95% vô nghĩa nếu 95% dữ liệu là ham và mô hình luôn dự đoán ham.

Một hợp đồng phân tích nên ghi quần thể mục tiêu, thời điểm dự báo, horizon, đơn vị quan sát, nguồn nhãn, thông tin sẵn có, độ đo, mô hình đối chứng và điều kiện không được ngoại suy. Với nhà ở, “dự báo giá giao dịch cuối mỗi căn ở giai đoạn sau trong cùng khu vực” khác “định giá mọi căn chưa từng giao dịch”. Chỉ dữ liệu bán được quan sát có thể không đại diện nhà chưa bán. Đầu ra của mô hình không tự trở thành giá trị thị trường có thể giao dịch.

## Các loại dữ liệu và hệ thống

Dữ liệu quan hệ có bảng, khóa và quan hệ. Dữ liệu giao dịch chứa tập mục có độ dài thay đổi. Kho dữ liệu tích hợp lịch sử theo chủ đề và chiều phân tích. Chuỗi thời gian có thứ tự và phụ thuộc trễ; dữ liệu panel có cả thực thể lặp và thời gian. Văn bản thường có số chiều lớn và nhiều phần tử bằng 0; đồ thị có cạnh là thông tin cốt lõi; ảnh có cấu trúc không gian; dòng dữ liệu có thể không lưu hết. Chọn mô hình phải bắt đầu từ biểu diễn phù hợp, không từ tên thuật toán đang phổ biến.

Hệ khai phá có thể phân loại theo nguồn dữ liệu, loại tri thức tìm, kỹ thuật dùng, miền ứng dụng và mức tương tác. Góc nhìn cơ sở dữ liệu chú trọng truy vấn, lưu trữ và tính toán quy mô lớn; góc nhìn thống kê chú trọng biến thiên, giả định và sai số; góc nhìn học máy chú trọng tổng quát hóa và tối ưu. Một hệ hữu ích kết hợp cả ba. Ngay cả khi mô hình phù hợp, phép nối dữ liệu sai khóa vẫn làm kết quả phân tích sai.

Thách thức phương pháp gồm kiểm định nhiều giả thuyết khi thử rất nhiều mẫu; tính không đồng nhất và thiếu dữ liệu; tương tác với tri thức miền; tính tăng trưởng theo số dòng, chiều và số giá trị phân biệt; quyền riêng tư và khả năng giải thích. Tốc độ không chỉ là thời gian `.fit()`: cần tính đọc dữ liệu, tạo đặc trưng, lựa chọn siêu tham số, kiểm tra và vận hành. Dữ liệu lớn không bù được nhãn sai có hệ thống.

## Ví dụ và tự kiểm tra

LAB-KDD cho thấy số dòng Superstore, số đơn và số khách khác nhau. Nếu tính giá trị đơn trung bình bằng `Sales.mean()`, mẫu số là dòng hàng, không phải đơn. Công thức đúng cho trung bình giá trị đơn là tổng Sales chia số Order ID distinct, với điều kiện dữ liệu đã xác định đầy đủ dòng của mỗi đơn. Nếu một đơn bị thiếu dòng, không thể “sửa” bằng đổi thuật toán.

Bài tập: phân biệt bốn câu hỏi: tổng doanh thu, nhóm khách tương tự, dự báo đơn hủy và các cặp hàng xuất hiện chung. Lời giải lần lượt là tổng hợp mô tả, clustering, supervised classification và association mining. Câu hỏi lỗi: nếu mô hình dự báo hủy dùng ngày hoàn tiền, chuyện gì xảy ra? Lời giải: thông tin phát sinh sau nhãn làm rò rỉ tương lai; phải loại hoặc thiết kế lại thời điểm dự báo. Vận dụng: viết hợp đồng phân tích cho nghỉ việc nhân sự, nêu rõ ngày chốt đặc trưng và kỳ hạn nhãn trước khi chọn thuật toán.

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

## Bài tập có lời giải

Bài 1: nếu xác suất tiên nghiệm tăng từ 1% lên 10% trong ví dụ Bayes, xác suất hậu nghiệm là bao nhiêu? Lời giải: $0.09/(0.09+0.045)=2/3$. Giữ độ nhạy/độ đặc hiệu không đồng nghĩa giữ độ chuẩn xác khi tỷ lệ nền đổi.

Bài 2: vì sao $X^TX$ không khả nghịch khi một cột gấp đôi cột khác? Lời giải: tồn tại vector khác 0 trong null space, nên $v^TX^TXv=\|Xv\|^2=0$. Có nhiều bộ hệ số cho cùng dự đoán. Bài lỗi: thêm ridge alpha bất kỳ mà không thang đo có công bằng giữa cột USD và tỷ lệ không? Không, mức phạt áp trên hệ số phụ thuộc đơn vị; cần thang đo hoặc giải thích penalty có chủ đích.

# Hiểu dữ liệu, thống kê và phụ thuộc

## Thang đo quyết định phép tính có nghĩa

Nominal chỉ biểu thị khác nhau, ví dụ mã vùng; ordinal có thứ tự nhưng khoảng cách chưa được định lượng, ví dụ hài lòng thấp/vừa/cao; interval có chênh lệch bằng nhau nhưng zero quy ước; ratio có zero thực và tỷ số có ý nghĩa. Mã bưu chính đọc thành int không làm nó thành đại lượng liên tục. Mã lớp 0,1,2 không ngụ ý khoảng cách lớp 0-2 gấp đôi 0-1.

Phân loại theo cấu trúc khác thang đo: cross-section là nhiều đối tượng trong một lát; time series là chuỗi một đối tượng qua thời gian; panel là nhiều đối tượng lặp. Nguồn sơ cấp/thứ cấp nói cách thu thập, không quyết định dữ liệu sạch hay đáng tin. Cần kiểm toán coverage, đơn vị, khung lấy mẫu, cơ chế thiếu dữ liệu và thời điểm cập nhật.

## Thống kê mô tả và trực quan hóa

Trung bình, trung vị và mode là ba khái niệm khác nhau. Dữ liệu nhiều mode có thể biểu thị hỗn hợp nhóm. Quantile phụ thuộc quy tắc nội suy; do đó khi tính IQR từ mẫu nhỏ cần thống nhất phương pháp. Histogram nhạy bề rộng bin, mật độ không phải xác suất tại một điểm; boxplot nén thông tin nhưng che đa mode. Scatter cần alpha hoặc lấy mẫu khi chồng điểm; log thang đo thay đổi cách đọc khoảng cách.

Pearson đo liên hệ tuyến tính: $r=\sum_i(x_i-\bar x)(y_i-\bar y)/\sqrt{\sum_i(x_i-\bar x)^2\sum_i(y_i-\bar y)^2}$. Tính hệ số không đòi phân phối chuẩn; các kiểm định và khoảng tin cậy cổ điển có giả định bổ sung. $r=0$ không loại quan hệ phi tuyến: với X đối xứng quanh 0 và Y=X², tương quan có thể bằng 0 dù Y được xác định hoàn toàn bởi X.

Spearman là Pearson của hạng. Công thức $1-6\sum_i d_i^2/[n(n^2-1)]$ áp trực tiếp khi không có hạng trùng; có ties phải dùng average ranks và tương quan hoặc hiệu chỉnh đúng. Ngưỡng “0.8 mạnh” trong slide là quy ước minh họa, không quy luật mọi lĩnh vực. Tương quan cao không chứng minh hai đặc trưng tương đương hoặc một biến gây biến kia.

Nghịch lý Simpson trong LAB-DIST: nhóm A có 81/87 thành công ở nhóm easy và 192/263 ở hard; B là 234/270 và 55/80. A tốt hơn trong từng nhóm, nhưng gộp A=273/350 còn B=289/350. Tỷ trọng nhóm thay đổi làm đảo kết luận. Không tự chọn cách phân tầng theo kết quả muốn có; cần mô hình nguyên nhân và thiết kế nghiên cứu phù hợp.

## Khoảng cách và độ tương đồng

Với $p\ge 1$, khoảng cách Minkowski: $d_p(x,y)=(\sum_j|x_j-y_j|^p)^{1/p}$, p=1 là Manhattan, p=2 Euclidean, p tiến vô cùng là Chebyshev. Biến tiền có độ lớn hàng trăm nghìn có thể lấn át biến số phòng chỉ có vài đơn vị trong phép tính khoảng cách. Khoảng cách Mahalanobis dùng hiệp phương sai nghịch đảo để xét hướng và tương quan, nhưng hiệp phương sai kém điều kiện hoặc d lớn hơn n làm ước lượng khó; cần điều chuẩn.

Cosine là $x^Ty/(\|x\|\|y\|)$, hữu ích cho văn bản thưa khi hướng quan trọng hơn độ dài. Không định nghĩa cho vector 0 nếu chưa có quy ước. Jaccard của hai tập là giao/hợp và bỏ đồng vắng mặt; với giỏ hàng, hai người đều không mua hàng nghìn món không nên tự động coi rất giống nhau. Simple matching lại coi 0-0 có thông tin, phù hợp ngữ cảnh khác.

Gower gộp các khoảng cách từng thuộc tính sau chuẩn hóa theo khoảng biến thiên hoặc mức phân loại, dùng trọng số chỉ trên thuộc tính có quan sát. Ví dụ tuổi 20 và 40 với khoảng biến thiên 40 cho khoảng cách 0.5; vùng khác nhau cho 1; trung bình là 0.75. Ordinal cần map rank và thang đo có giải thích, không coi mọi mức cách đều nếu không chấp nhận giả định đó. Khi khoảng biến thiên=0, cột không đóng góp hoặc được xử lý riêng.

Lời nguyền số chiều có nhiều mặt: thể tích không gian tăng, dữ liệu thưa, láng giềng khó xác định, khoảng cách gần/xa có thể tập trung. Thêm các cột nhiễu có thể phá silhouette ngay khi cấu trúc 2D không đổi. Giảm chiều phải dựa vào mục tiêu; PCA giữ phương sai không bảo đảm giữ thông tin phân loại ít phương sai.

## Entropy, cross-entropy và KL

Self-information của một kết quả có xác suất p là $-\log_2 p$; entropy là kỳ vọng của self-information, $H(P)=-\sum_i p_i\log_2p_i$. Một sự kiện hiếm có self-information cao, nhưng không có nghĩa một phân phối hầu như luôn cho cùng kết quả có entropy cao. Entropy cực đại bằng log₂m với m kết quả đồng xác suất. Dùng quy ước $0\log 0=0$.

Cross-entropy $H(P,Q)=-\sum_i p_i\log q_i$ đo chi phí kỳ vọng khi P là phân phối đúng còn Q dùng để mã hóa/mô hình hóa. $D_{KL}(P\|Q)=\sum_i p_i\log(p_i/q_i)=H(P,Q)-H(P)$, không đối xứng và không thỏa bất đẳng thức tam giác. Nếu p>0 nhưng q=0, KL vô hạn. Không gọi nó là khoảng cách độ đo.

Cho P=(0.5,0.5), Q=(0.9,0.1), H(P)=1 bit, cross-entropy khoảng 1.737 và KL khoảng 0.737 bit. Đảo P,Q cho kết quả khác. Entropy thị phần mô tả độ phân tán, nhưng entropy cao không tự chứng minh cạnh tranh hoàn hảo; cấu trúc ngành, rào cản và hành vi cần bằng chứng khác. KL ước lượng từ histogram nhạy bin và làm trơn.

## Copula và phụ thuộc đuôi

Theo biểu diễn Sklar, $F_{XY}(x,y)=C(F_X(x),F_Y(y))$. Với biên liên tục, copula xác định duy nhất trên miền liên quan. Với biên rời rạc, tính duy nhất không còn theo cùng nghĩa. Khi có mật độ đủ trơn: $f_{XY}=f_X f_Y c(F_X,F_Y)$; công thức mật độ này không áp máy móc cho biến rời rạc. Copula mô tả phụ thuộc, không thay thế ước lượng biên hoặc thẩm định dữ liệu.

Gaussian copula là $C_\rho(u,v)=\Phi_\rho(\Phi^{-1}(u),\Phi^{-1}(v))$. Với $|\rho|<1$, hệ số phụ thuộc đuôi tiệm cận bằng 0, nhưng đồng xuất hiện cực trị ở ngưỡng hữu hạn vẫn có thể lớn. Clayton với theta>0: $C=(u^{-\theta}+v^{-\theta}-1)^{-1/\theta}$, phụ thuộc đuôi dưới $\lambda_L=2^{-1/\theta}$ và đuôi trên 0. Gumbel với theta≥1: $C=\exp\{-[( -\log u)^\theta+(-\log v)^\theta]^{1/\theta}\}$, đuôi trên $\lambda_U=2-2^{1/\theta}$ và đuôi dưới 0, trừ các giới hạn suy biến cần xét riêng.

Tại theta=1, Gumbel là độc lập vì $\exp(\log u+\log v)=uv$. Với theta=2, Clayton có lambda dưới khoảng 0.7071 còn Gumbel có lambda trên khoảng 0.5858. LAB-COPULA mô phỏng Gaussian copula và đổi biên sang lognormal/exponential. Giữ cùng copula không giữ Pearson giữa biến gốc; phụ thuộc thứ hạng là góc nhìn khác. Chọn họ copula phải dựa dữ liệu và kiểm tra độ phù hợp, không chỉ vì câu chuyện “sụp đổ cùng nhau”.

## Tự kiểm tra và lời giải

Bài khái niệm: tại sao không tính trung bình mã vùng? Vì phép cộng/khoảng cách trên mã không có ý nghĩa đo lường. Bài tính: Jaccard của {A,B} và {B,C} là 1/3. Bài lỗi: dùng công thức Spearman không ties cho (1,2,2,4) là sai vì rank trùng. Bài vận dụng: nếu thang đo một biến lên 1000 lần, Pearson không đổi khi hệ số dương, nhưng Euclidean thay đổi; hãy dùng LAB-DIST để kiểm chứng và giải thích ảnh hưởng lên kNN.

# Python và hệ thư viện cho khai phá dữ liệu

## Hệ thống kiểu, hàm và vector hóa

Python list chứa tham chiếu đến đối tượng, NumPy ndarray là mảng có dtype và shape. `a*b` của ndarray là nhân từng phần tử; `a@b` là nhân ma trận. Broadcasting so từ chiều cuối: hai kích thước phải bằng nhau hoặc một bằng 1 [@numpy]. Với X shape (n,d), `X-X.mean(axis=0)` trừ trung bình từng cột; `axis=1` cho vector (n,) có thể không broadcast như mong muốn, cần `keepdims=True` khi trừ theo hàng.

Slice NumPy thường là view chia sẻ bộ nhớ; advanced indexing thường trả copy. Khi muốn sửa độc lập, `.copy()` tường minh. pandas Series có index, phép toán tự căn chỉnh nhãn; ghép hai Series khác index có thể sinh NaN dù cùng độ dài. Không gán bằng chained indexing; dùng `.loc[mask, column]` để ý định rõ và tương thích thay đổi copy-on-write. Dtype object thường báo trộn số và chuỗi, cần kiểm tra trước khi model nhận dữ liệu.

Hàm nên nhận dữ liệu qua tham số và trả kết quả, không âm thầm dựa vào biến toàn cục. Trong notebook, state ẩn là nguồn lỗi: chạy cell cuối sau khi đã chạy một phiên cũ có thể thành công dù Run all mới sẽ thất bại. Vì vậy bản bàn giao chạy từ kernel và thư mục sạch. Random generator cục bộ tốt hơn liên tục thay global seed của thư viện không liên quan.

## Đọc dữ liệu, groupby, merge và pivot

`read_csv` parse dấu phân cách ngoài ô, không tự hiểu rằng chuỗi trong cột Transaction là danh sách mặt hàng. `read_excel` cần engine như openpyxl; Excel có thể chứa header lệch, ô merge hoặc dòng tổng, nên luôn xem schema và vài hàng. Date parsing cần format rõ khi có thể: 01/02 dễ bị hiểu là ngày 1 tháng 2 hoặc ngày 2 tháng 1.

`groupby` tạo các nhóm theo khóa rồi aggregate; `transform` trả kết quả theo từng hàng gốc để tính tỷ trọng nhóm. `pivot` đòi cặp khóa duy nhất; `pivot_table` có aggregate nên có thể che dữ liệu trùng nếu dùng mà không kiểm tra. Merge many-to-many tạo tích các cặp khớp: hai dòng A ở trái và ba dòng A ở phải sinh sáu dòng. Dùng `validate='many_to_one'` khi dimension phải duy nhất [@pandas]. Không loại duplicate khóa một cách mù quáng để ép merge chạy.

Trong LAB-OLAP, dimension sản phẩm dùng tổ hợp thuộc tính thực có trong bản dữ liệu cố định. Đây là lựa chọn cho bài học, không thay thiết kế slowly changing dimension trong hệ thực tế. Kiểm tra số dòng và tổng measure trước/sau join là các bất biến quan trọng. Nếu key thiếu, left join giữ dòng nhưng thêm null dimension; inner join có thể âm thầm mất doanh thu.

## Vai trò từng thư viện

NumPy cung cấp ndarray, vector hóa và đại số tuyến tính; pandas quản lý bảng có nhãn; SciPy có khoảng cách, phân phối xác suất, kiểm định và linkage; Matplotlib là lớp figure/axes để điều khiển biểu đồ; Seaborn hỗ trợ thống kê trực quan theo DataFrame. Biểu đồ Seaborn có thể aggregate ngầm, nên biết hàm đang vẽ raw observations, estimator hay khoảng bất định.

scikit-learn dùng giao diện estimator: `fit` học, `transform` đổi biểu diễn, `predict` cho nhãn/giá trị, `decision_function` cho điểm đánh giá, `predict_proba` cho xác suất ước lượng. Điểm đánh giá không tự là xác suất. Pipeline bảo đảm cùng chuỗi biến đổi khi dự đoán và CV; ColumnTransformer xử lý nhóm cột khác nhau. mlxtend hỗ trợ transaction encoding và frequent patterns; API `association_rules` được giữ ở phiên bản đã thử [@mlxtend]. openpyxl đọc workbook, NetworkX xử lý graph; SQLite thuộc thư viện chuẩn Python, không cần máy chủ.

`n_jobs` không luôn làm nhanh hơn vì overhead và tranh chấp luồng. Mảng khoảng cách (n,n) dùng O(n²) bộ nhớ; n=100,000 cần khoảng 80 GB chỉ cho float64 matrix. Không gọi cdist trên toàn dữ liệu lớn vì thấy code ví dụ nhỏ chạy được. Dùng chunking, neighbor index phù hợp, MiniBatch hoặc biểu diễn thưa khi cần. Bản giáo dục ưu tiên nhìn rõ cơ chế trên mẫu nhỏ, không tuyên bố có khả năng production.

## Bài tập và lời giải

Dự đoán shape của `X[:,None,:]-C[None,:,:]` với X=(n,d), C=(k,d): kết quả (n,k,d). Lấy bình phương rồi sum axis=2 tạo (n,k), argmin axis=1 cho n nhãn. Đây là lõi gán cụm của k-means. Bộ nhớ trung gian O(nkd), vì vậy với dữ liệu lớn nên chunk hoặc dùng công cụ tối ưu.

Bài lỗi: merge bảng khách có hai dòng cùng Customer ID vào fact rồi tổng Sales. Lời giải: doanh thu bị nhân đôi theo số hàng khớp. Không chữa bằng chia đôi tổng, vì multiplicity có thể khác từng khách; cần quyết định phiên bản dimension hoặc grain đúng và kiểm tra khóa trước nối. Vận dụng: viết hàm đọc dữ liệu nhận `Path`, kiểm tra cột bắt buộc và báo đường dẫn chính xác khi thiếu, như hàm load trong LAB-SETUP.
