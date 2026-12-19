## Đề cuối kỳ B

### Phần trắc nghiệm: 2 điểm

**Câu 1 (0.5 điểm).** Với hai phân phối rời rạc P,Q, phát biểu nào đúng về $D_{KL}(P\|Q)$?

A. Luôn đối xứng khi đổi P,Q.

B. Có thể vô hạn nếu tồn tại i với p_i>0 nhưng q_i=0.

C. Luôn nằm trong khoảng [0,1].

D. Luôn là một khoảng cách metric.

**Câu 2 (0.5 điểm).** Ngưỡng phân loại 0.5:

A. Luôn tối ưu cho mọi mục tiêu phân loại.

B. Chỉ có thể dùng khi tỷ lệ dương bằng 50%.

C. Là một lựa chọn cần được đánh giá theo score, calibration và chi phí sai lầm.

D. Không bao giờ là một lựa chọn hợp lệ.

**Câu 3 (0.5 điểm).** Giữ TPR=t>0 và FPR=f>0 của một bộ phát hiện; khi tỷ lệ nền positive p giảm trong (0,1), precision:

A. Tăng nghiêm ngặt.

B. Giảm nghiêm ngặt.

C. Luôn giữ nguyên.

D. Không phụ thuộc p.

**Câu 4 (0.5 điểm).** Dùng `daily.rolling(7).mean()` làm đặc trưng để dự đoán chính doanh thu của ngày đang nằm ở cuối cửa sổ:

A. Luôn hợp lệ vì rolling là thao tác không dùng nhãn.

B. Có thể làm rò rỉ target vì cửa sổ chứa chính doanh thu cần dự đoán.

C. Chỉ sai khi doanh thu âm.

D. Có thể khắc phục bằng cách thay màu biểu đồ.

### Phần tự luận và tính toán: 5 điểm

**Câu 5 (1.5 điểm).** Một bộ phát hiện có tỷ lệ nền dương thật 0.01, độ nhạy 0.9 và tỷ lệ dương tính giả 0.05. Tính xác suất dương thật khi đã có cảnh báo. Giải thích vì sao độ nhạy cao không bảo đảm precision cao.

**Câu 6 (1.5 điểm).** Thực hiện PCA cho ba điểm (1,1),(2,2),(3,3), dùng covariance mẫu với mẫu số n-1 và không chuẩn hóa phương sai riêng từng cột. Tính vector trung bình, ma trận covariance, các eigenvalues, một hướng PC thứ nhất và tỷ lệ phương sai được giữ khi lấy một PC.

**Câu 7 (2 điểm).** Phân biệt phát hiện ngoại lệ trong mẫu với phát hiện trường hợp mới; giải thích ngoại lệ toàn cục, theo ngữ cảnh và theo tập hợp. Với dữ liệu nhiệt độ không có nhãn đối chiếu và không ghi thời điểm quan sát, có thể báo cáo gì và chưa thể kết luận gì?

### Phần phân tích quy trình: 3 điểm

**Câu 8 (3 điểm).** Mục tiêu là dự báo cả tháng tới tại ngày chốt hôm nay. Một quy trình dùng doanh thu thực của các ngày test để tính lag 1 và rolling mean, chọn alpha của Ridge theo test MAE thấp nhất rồi gọi permutation importance là tác động nhân quả. Hãy xây dựng lại pipeline hợp lý, nêu ít nhất một baseline và phân tích tối thiểu ba giới hạn suy luận.

## Lời giải trắc nghiệm đề cuối kỳ B

### Câu 1: chọn B

Theo định nghĩa $D_{KL}(P\|Q)=\sum_i p_i\log(p_i/q_i)$. Nếu p_i>0 mà q_i=0, mô hình Q gán xác suất 0 cho một kết quả có thể xảy ra dưới P; đóng góp tương ứng tiến tới vô hạn. Vì vậy B đúng. Trường hợp p_i=0 được xử lý theo quy ước giới hạn và không giống trường hợp vừa xét.

A sai vì hệ số trọng số trong tổng là p_i, nên đổi P,Q nói chung làm đổi giá trị. C sai vì KL không bị chặn trên bởi 1 và còn có thể vô hạn. D sai vì một metric đòi tính đối xứng và bất đẳng thức tam giác, trong khi KL nói chung không thỏa. Sự không âm của KL không đủ để gọi nó là một metric.

### Câu 2: chọn C

Ngưỡng chuyển score thành quyết định phải phù hợp ý nghĩa score và mục tiêu sử dụng. Với xác suất đã hiệu chuẩn và hai loại sai lầm có cùng chi phí trong một mô hình quyết định đơn giản,0.5 có thể hợp lý. Khi chi phí khác nhau, xác suất chưa hiệu chuẩn hoặc năng lực xử lý cảnh báo có giới hạn, cần đánh giá lựa chọn ngưỡng trên validation. Vì vậy C bao quát đúng điều kiện của bài toán.

A sai do không có một ngưỡng tối ưu mọi chi phí và phân phối. B sai vì tỷ lệ dương 50% không phải điều kiện cần để dùng 0.5; xác suất hậu nghiệm đã xét tỷ lệ nền cùng đặc trưng. D sai vì có các điều kiện khiến 0.5 hợp lệ như vừa nêu. Không chọn đáp án bằng một quy tắc tuyệt đối khác để thay cho quy tắc tuyệt đối ban đầu.

### Câu 3: chọn B

Áp định lý Bayes cho cảnh báo dương, ta có
$$precision(p)=\frac{tp}{tp+f(1-p)}=\frac{tp}{f+(t-f)p}.$$
Trong biểu thức này t và f là các hằng số dương đã được giữ cố định. Lấy đạo hàm theo p:
$$\frac{d\,precision}{dp}=\frac{tf}{[f+(t-f)p]^2}>0.$$
Như vậy precision tăng nghiêm ngặt theo p, hay giảm nghiêm ngặt khi p giảm; chọn B. Điều kiện f>0,t>0 và p∈(0,1) được nêu để tránh các trường hợp suy biến của kết luận nghiêm ngặt.

A sai về chiều biến đổi. C và D sai vì công thức còn phụ thuộc p, ngay cả khi hai đặc trưng của bộ phát hiện TPR/FPR được giữ nguyên. Về trực giác, khi dương thật hiếm hơn, các dương tính giả từ một quần thể âm lớn hơn có thể chiếm tỷ trọng cao trong tổng cảnh báo.

### Câu 4: chọn B

Cửa sổ rolling mặc định tại ngày t bao gồm cả quan sát ngày t. Nếu target là doanh thu y_t cần dự đoán trước khi biết nó, `rolling(7).mean()` chứa y_t ngay trong đặc trưng, nên không thể tạo feature này theo thông tin sẵn có tại thời điểm dự báo. B là phương án đúng. Với dự báo một bước, có thể dùng lịch sử đã dịch bằng `shift(1)` trước khi rolling.

A sai vì một phép biến đổi không cần gọi tham số y riêng vẫn có thể sử dụng chính cột target. C sai vì tính hợp lệ phụ thuộc thời điểm biết thông tin, không phụ thuộc dấu doanh thu. D không tác động đến logic dữ liệu hoặc thời gian, nên không thể sửa rò rỉ.

## Lời giải tự luận đề cuối kỳ B

### Câu 5: từ độ nhạy đến giá trị của cảnh báo

Ký hiệu D là trường hợp dương thật và A là sự kiện hệ thống phát cảnh báo. Dữ kiện cho $P(D)=0.01$, $P(A\mid D)=0.9$ và $P(A\mid\bar D)=0.05$. Cần tìm $P(D\mid A)$, không phải xác suất phát hiện khi đã biết dương thật.

Trước hết, tính xác suất nhận cảnh báo bằng công thức xác suất toàn phần:
$$P(A)=P(A\mid D)P(D)+P(A\mid\bar D)P(\bar D)$$
$$=0.9\times0.01+0.05\times0.99=0.009+0.0495=0.0585.$$
Sau đó dùng Bayes:
$$P(D\mid A)=\frac{P(A\mid D)P(D)}{P(A)}=\frac{0.009}{0.0585}=\frac2{13}\approx0.153846.$$
Vậy trong những trường hợp được cảnh báo, xác suất dương thật theo các giả định đã cho là khoảng 15.38%.

Có thể kiểm tra kết quả bằng quy mô giả định 10000 trường hợp. Số dương thật kỳ vọng là 100, trong đó 90 được phát hiện. Số âm thật là 9900, trong đó 495 bị cảnh báo nhầm. Tổng cảnh báo là 585, gồm 90 dương thật và 495 dương giả, nên precision=90/585 khớp tính toán Bayes. Đây là một cách minh họa theo tần số kỳ vọng, không phải khẳng định một mẫu ngẫu nhiên 10000 luôn có chính xác các số đếm đó.

Độ nhạy 0.9 nói về tỷ lệ phát hiện trong nhóm dương thật. Precision nói về thành phần của nhóm đã được cảnh báo. Do tỷ lệ nền dương chỉ 1%, nhóm âm lớn gấp 99 lần nhóm dương; ngay cả tỷ lệ dương giả 5% cũng tạo nhiều cảnh báo nhầm hơn cảnh báo đúng. Hai xác suất có điều kiện đảo chiều và không được đồng nhất. Kết luận này áp theo bộ thông số giả định, không tự xác lập giá trị của một hệ thống cụ thể ngoài dữ liệu đã thẩm định.

*Phân bổ điểm:* 1 điểm cho xác định sự kiện, công thức toàn phần và Bayes; 0.5 cho diễn giải theo tần số và phân biệt sensitivity/precision.

### Câu 6: PCA tính tay

Tập dữ liệu có n=3 điểm trong không gian hai chiều. Vector trung bình là
$$\bar x=\left(\frac{1+2+3}{3},\frac{1+2+3}{3}\right)=(2,2).$$
Trừ vector trung bình khỏi từng điểm tạo ma trận dữ liệu đã định tâm:
$$X_c=\begin{pmatrix}-1&-1\\0&0\\1&1\end{pmatrix}.$$
Ma trận covariance mẫu dùng mẫu số n-1=2:
$$S=\frac{X_c^TX_c}{2}=\frac12\begin{pmatrix}2&2\\2&2\end{pmatrix}=\begin{pmatrix}1&1\\1&1\end{pmatrix}.$$
Hai variance trên đường chéo đều bằng 1 và covariance bằng 1, phù hợp dữ liệu nằm đúng trên đường x2=x1.

Các trị riêng được tìm từ phương trình đặc trưng:
$$\det(S-\lambda I)=(1-\lambda)^2-1=\lambda(\lambda-2)=0.$$
Do đó $\lambda_1=2$ và $\lambda_2=0$, sắp theo thứ tự giảm dần. Với trị riêng lớn nhất 2, phương trình $Sv=2v$ cho v1=v2. Chuẩn hóa độ dài bằng 1, chọn
$$v_1=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}.$$
Hướng trực giao có thể chọn $v_2=(1,-1)^T/\sqrt2$; nó ứng với trị riêng 0. Chọn dấu ngược cho một vector riêng cũng đúng, vì hướng chiếu không thay đổi.

Tọa độ trên PC thứ nhất là tích vô hướng của mỗi hàng X_c với v1:
$$z=X_cv_1=\begin{pmatrix}-\sqrt2\\0\\\sqrt2\end{pmatrix}.$$
Tỷ lệ phương sai được giữ khi chỉ lấy một PC là
$$\frac{\lambda_1}{\lambda_1+\lambda_2}=\frac2{2+0}=1=100\%.$$
Vì mọi điểm nằm trên một đường thẳng qua tâm, phép tái tạo $\hat X_c=zv_1^T$ trả đúng X_c; thêm lại trung bình trả dữ liệu ban đầu. Đây là trường hợp hạng 1 đặc biệt, không phải bảo đảm một PC luôn giữ 100% phương sai của dữ liệu hai chiều nói chung.

*Phân bổ điểm:* 0.5 cho mean, định tâm và covariance đúng mẫu số; 0.5 cho trị riêng và hướng chuẩn hóa; 0.5 cho tỷ lệ giữ, tọa độ hoặc kiểm tra tái tạo cùng diễn giải.

### Câu 7: ngoại lệ và giới hạn khi thiếu nhãn

Phát hiện ngoại lệ trong mẫu xét các điểm đang có để tìm những điểm khác phần còn lại theo tiêu chuẩn đã chọn. Dữ liệu huấn luyện có thể chứa chính các điểm cần phát hiện. Ngược lại, phát hiện trường hợp mới thường học một miền bình thường từ dữ liệu tham chiếu tương đối sạch, rồi đánh giá các quan sát đến sau. Hai thiết lập có thể dùng các họ mô hình gần nhau nhưng khác giả định về dữ liệu học và cách dùng kết quả. Chẳng hạn, LOF mặc định cho outlier detection không được sử dụng như một estimator novelty trên điểm mới mà không chuyển sang cấu hình và quy tắc phù hợp.

Ngoại lệ toàn cục là một điểm khác phần lớn dữ liệu khi xét toàn bộ phạm vi. Ngoại lệ theo ngữ cảnh chỉ bất thường sau khi giữ một bối cảnh cụ thể, ví dụ một mức nhiệt bình thường vào mùa hè nhưng khác thường trong một mùa hoặc địa điểm khác. Ngoại lệ tập hợp là một nhóm hoặc chuỗi có cấu trúc bất thường dù từng giá trị riêng có thể không cực đoan; ví dụ một chuỗi cảm biến giữ nguyên giá trị quá lâu trong khi thường biến động. Việc xác định hai loại sau cần có dữ liệu bối cảnh hoặc thứ tự tương ứng.

Với bảng nhiệt độ chỉ có high/low, không có nhãn đối chiếu và không ghi thời điểm, ta vẫn có thể mô tả phân phối, tính score theo IQR, LOF, Isolation Forest hoặc mô hình khác, báo số và tỷ lệ cảnh báo ở một ngưỡng, xem các phương pháp đồng thuận ở điểm nào và kiểm tra độ nhạy khi đổi ngưỡng. Có thể lập danh sách cần kiểm tra lại từ nguồn. Những kết quả này là dấu hiệu theo mô hình, không phải xác nhận giá trị quan sát sai.

Chưa có nhãn thì không thể tính accuracy, precision, recall hay F1 theo nghĩa đánh giá đúng/sai thực nghiệm. Chưa có timestamp thì không thể tự gán mùa, tạo lag hay kết luận về bất thường theo thời gian chỉ từ thứ tự dòng. Đơn vị nhiệt độ và quy trình đo cũng cần được xác minh; không tự đổi thành °C hoặc gọi cực trị là lỗi thiết bị. Nếu muốn đánh giá thật, phải bổ sung metadata, quy trình kiểm tra hoặc tập nhãn phù hợp, đồng thời tránh chỉ review những điểm thuận với kết luận mong muốn.

Như vậy, báo cáo hợp lệ dừng ở độ bất thường theo phương pháp và khả năng cần rà soát. Nó không suy trực tiếp thành gian lận, lỗi hay nguy cơ đã được xác nhận. Thiếu bằng chứng không khiến mọi phân tích vô ích, nhưng giới hạn loại kết luận được phép đưa ra.

*Phân bổ điểm:* 1 điểm cho hai thiết lập và ba loại ngoại lệ với ví dụ; 1 điểm cho các báo cáo hợp lệ, metric chưa tính được và dữ liệu cần bổ sung.

### Câu 8: dự báo nhiều bước và giới hạn nhân quả

Điều kiện quyết định của đề bài là dự báo cả tháng tại ngày chốt hôm nay, gọi là forecast origin t0. Ở t0, doanh thu thực của mọi ngày sau t0 chưa được quan sát. Vì vậy dùng actual của ngày test để tạo lag 1 cho ngày test kế tiếp không đúng với giao thức nhiều bước đang được đánh giá. Quy trình đó có thể phù hợp một bài dự báo một bước được cập nhật mỗi ngày, nhưng không phải bài toán đã nêu. Cần thay thiết kế dữ liệu trước khi so MAE.

Trước hết, xác định tần suất, số bước H của tháng và những biến thật sự biết tại t0. Lịch, ngày trong tuần hoặc kế hoạch đã công bố có thể biết trước; doanh thu tương lai thì không. Chọn các origin trong quá khứ, tại mỗi origin chỉ dùng lịch sử tới origin đó để tạo train features. Các phép điền thiếu, chuẩn hóa và lựa chọn đặc trưng đều được học từ phần train tương ứng.

Có hai thiết kế phổ biến. Với dự báo trực tiếp, học một mô hình cho từng horizon h để ánh xạ thông tin biết tại origin sang y(t0+h). Với dự báo đệ quy, dùng mô hình một bước để dự đoán t0+1, đưa giá trị dự đoán này vào lịch sử giả lập để tính bước tiếp; không được thay nó bằng actual chưa biết. Rolling mean cho các bước sau cũng phải được tạo từ lịch sử có sẵn và những dự đoán đã sinh theo đúng giao thức. Sai số có thể tích lũy trong cách đệ quy; cách trực tiếp có chi phí và lượng dữ liệu cho từng horizon khác.

Để chọn alpha của Ridge, dùng rolling-origin hoặc expanding-window CV hoàn toàn bên trong giai đoạn phát triển. Ở mỗi lượt, dự báo đủ H bước và chấm theo cùng quy tắc sẽ dùng ở test cuối. Có thể tối ưu MAE trung bình theo horizon hoặc một hàm trọng số đã được xác định trước. Khi đã chọn cấu hình, fit trên lịch sử cho phép và đánh giá trên một giai đoạn test chưa dùng trong lựa chọn. Alpha được chọn theo test MAE trong quy trình ban đầu phải được xem là đã dùng test để phát triển, không còn một đánh giá độc lập.

Một baseline phù hợp là seasonal naive, chẳng hạn dùng mẫu tuần cuối đã biết và lặp theo thứ trong tuần cho cả tháng. Cần bảo đảm baseline cũng chỉ dùng thông tin biết tại t0: với horizon vượt 7 ngày, không được lấy actual của tuần test trước nếu ngày đó vẫn nằm sau origin. Có thể bổ sung dự báo hằng theo trung bình/median lịch sử làm mốc đơn giản. Mọi mô hình và baseline phải được so trên cùng các origin, horizon và ngày hợp lệ.

Permutation importance đo thay đổi chất lượng dự đoán khi xáo một biến theo thủ tục đã chọn. Nó không ngẫu nhiên hóa một can thiệp nghiệp vụ và không tự nhận diện tác động nhân quả. Các feature tương quan có thể thay thế nhau; cách xáo cũng có thể tạo tổ hợp không xuất hiện trong thực tế. Muốn kết luận tăng một yếu tố làm tăng doanh thu, cần một thiết kế nhận diện nhân quả và các giả định được bảo vệ riêng.

Cuối cùng, báo cáo cần nêu ít nhất các giới hạn: dữ liệu bán lẻ có thể thiếu ngày hoặc không phân biệt không bán với không ghi nhận; quy luật theo mùa và quan hệ feature-target có thể thay đổi; kết quả phụ thuộc horizon và origin; biến ngoại sinh có thể chưa biết trước; thử nhiều mô hình trên cùng test làm lạc quan kết quả. Những giới hạn này phải gắn với dữ liệu thật, không chỉ liệt kê thuật ngữ. Kết luận hợp lệ là chất lượng dự báo theo giao thức đã kiểm tra, chưa phải hiệu quả của một chính sách hay bảo đảm cho mọi giai đoạn tương lai.

*Phân bổ điểm:* 1.5 cho thông tin tại origin, dự báo direct/recursive và CV train; 0.5 cho baseline đúng thông tin; 1 cho giới hạn và phân biệt dự đoán với nhân quả.
