# Đề ôn tập và lời giải theo hình thức đánh giá

## Quy ước làm bài và chấm bài

Ba đề dưới đây được tự biên soạn để ôn tập, không phải đề thi chính thức của học phần. Mỗi đề có thời lượng 75 phút và thang điểm 10, gồm bốn câu trắc nghiệm (2 điểm), ba câu tự luận/tính toán (5 điểm) và một câu phân tích quy trình hoặc code (3 điểm). Thời lượng tham khảo đề cương; số câu, nội dung và cách chia điểm là thiết kế của tài liệu này.

Khi làm trắc nghiệm, chọn một phương án tốt nhất theo dữ kiện và giả định đã nêu. Lời giải trắc nghiệm chỉ rõ đáp án, lập luận quyết định và điểm sai của từng phương án còn lại. Với câu tự luận, cần trình bày theo một mạch suy luận: xác định dữ kiện và mục tiêu; nêu định nghĩa, công thức hoặc nguyên tắc; thay số hoặc thực hiện các bước; kiểm tra điều kiện; kết luận gắn với câu hỏi. Không thay lời giải bằng một danh sách từ khóa, một con số cuối hoặc tên thuật toán.

Thang điểm được đặt sau lời giải để tách tiêu chí chấm khỏi lập luận. Những cách giải khác vẫn được chấp nhận nếu đúng điều kiện, giữ nhất quán ký hiệu và dẫn tới kết luận được bảo vệ bằng lý lẽ. Khi đề thiếu thông tin để suy một kết luận mạnh, người làm cần nêu giới hạn thay vì tự bổ sung dữ kiện không có.

## Đề giữa kỳ

### Phần trắc nghiệm: 2 điểm

**Câu 1 (0.5 điểm).** Cột `Postal Code` được đọc thành kiểu số nguyên. Cách xử lý hợp lý nhất là:

A. Tính trung bình cột này để mô tả vị trí địa lý trung bình.

B. Xác định ý nghĩa của mã trước khi chọn cách biểu diễn và mã hóa.

C. Luôn dùng StandardScaler vì mọi cột số đều là biến định lượng.

D. Đổi sang kiểu số thực để biến cột này thành đại lượng liên tục.

**Câu 2 (0.5 điểm).** Trong đánh giá chéo, lý do đưa bước điền giá trị thiếu vào Pipeline là:

A. Bảo đảm mọi mô hình đều có độ chính xác cao hơn.

B. Bảo đảm tham số điền được học từ phần huấn luyện của từng lượt chia.

C. Bảo đảm thời gian tính luôn giảm.

D. Cho phép dùng nhãn tập kiểm tra để chọn giá trị điền tốt nhất.

**Câu 3 (0.5 điểm).** Luật A→B có confidence bằng 0.8 và mặt hàng B xuất hiện trong 90% giao dịch. Lift của luật:

A. Lớn hơn 1.

B. Bằng 1.

C. Nhỏ hơn 1.

D. Không xác định được từ dữ kiện đã cho.

**Câu 4 (0.5 điểm).** Đại lượng nào nói chung không thể tổng hợp từ tháng lên quý bằng cách cộng trực tiếp ba giá trị tháng?

A. Tổng doanh thu, với cùng định nghĩa và đơn vị tiền.

B. Số dòng hàng giao dịch, khi mỗi dòng thuộc đúng một tháng.

C. Số khách hàng phân biệt trong từng tháng.

D. Tổng số lượng sản phẩm, khi giữ cùng đơn vị và phạm vi mặt hàng.

### Phần tự luận và tính toán: 5 điểm

**Câu 5 (1.5 điểm).** Cho mẫu $x=(1,2,3,8)$. Tính trung bình, trung vị và phương sai mẫu với mẫu số n-1. Giải thích một lợi thế và một giới hạn của trung vị khi mô tả thu nhập.

**Câu 6 (2 điểm).** Có năm giỏ hàng: ABC, AB, AC, BC, ABC. Với min_support=0.4, hãy lập các tập thường xuyên L1,L2,L3 bằng Apriori. Tính support, confidence và lift của A→B. Xác định tập thường xuyên maximal và giải thích thông tin bị mất khi chỉ lưu maximal patterns.

**Câu 7 (1.5 điểm).** Fact có grain là một dòng hàng giao dịch. Dimension Customer lưu hai phiên bản của cùng Customer ID. Phân tích hậu quả khi nối chỉ theo Customer ID; đề xuất cách nối đúng theo thời gian và nêu các điều kiện phải kiểm tra.

### Phần phân tích quy trình: 3 điểm

**Câu 8 (3 điểm).** Một quy trình gồm: đọc CSV; điền thiếu bằng trung bình toàn bảng; chuẩn hóa toàn bảng; chọn 10 biến tương quan cao nhất với y trên toàn bảng; chia ngẫu nhiên train/test; đánh giá chéo bộ phân loại trên train. Phân tích ít nhất ba nguồn rò rỉ hoặc sai thiết kế, rồi trình bày một quy trình thay thế đúng. Nếu một khách có nhiều dòng, cần xem xét điều gì khi chia tập?

## Lời giải trắc nghiệm đề giữa kỳ

### Câu 1: chọn B

Kiểu dữ liệu máy tính cho biết cách lưu và xử lý, còn thang đo cho biết phép toán nào có ý nghĩa. Mã bưu chính biểu thị một khu vực; chênh lệch giữa hai mã không mặc nhiên là khoảng cách địa lý. Vì vậy cần xác định ý nghĩa của cột trước khi quyết định xem nó là biến phân loại, khóa nối hay thông tin để suy ra đặc trưng vị trí. Phương án B đáp ứng nguyên tắc này.

A sai vì trung bình các mã không có diễn giải địa lý tự nhiên. C sai vì việc một cột được lưu bằng số không đủ để coi nó là đại lượng định lượng cần chuẩn hóa. D sai vì chuyển int sang float chỉ thay cách biểu diễn, không thay bản chất đo lường. Nếu muốn dùng vị trí số, phải có tọa độ hoặc một phép ánh xạ được giải thích, không chỉ ép kiểu.

### Câu 2: chọn B

Ở mỗi lượt đánh giá chéo, phần validation phải đóng vai trò dữ liệu chưa được dùng để học. Giá trị trung bình hoặc trung vị dùng điền thiếu là một tham số được ước lượng từ dữ liệu. Đặt imputer trong Pipeline làm cho thao tác fit của từng lượt chỉ sử dụng phần train, sau đó áp đúng tham số đã học lên phần validation. Đây là căn cứ chọn B.

A đưa ra bảo đảm về độ chính xác mà phương pháp không có: điền thiếu hợp lệ vẫn có thể không cải thiện một mô hình cụ thể. C không đúng vì Pipeline là cơ chế tổ chức và thực thi; thời gian còn phụ thuộc dữ liệu, số lượt chia và thuật toán. D đi ngược mục tiêu đánh giá độc lập vì đưa nhãn test vào lựa chọn tham số.

### Câu 3: chọn C

Theo định nghĩa, $lift(A\to B)=confidence(A\to B)/support(B)$. Thay dữ kiện đã cho:
$$lift=\frac{0.8}{0.9}=\frac89\approx0.8889<1.$$
Do đó chọn C. Trong tập giao dịch chứa A, xác suất thực nghiệm xuất hiện B là 80%, thấp hơn tỷ lệ nền 90% của B trong toàn bộ giao dịch. Confidence cao về trị tuyệt đối không đồng nghĩa một liên hệ dương so với tỷ lệ nền.

A sai về chiều so sánh; B chỉ đúng nếu confidence bằng support(B), điều không xảy ra ở đây. D sai vì công thức lift đã có đủ tử số và mẫu số, với mẫu số 0.9 khác 0. Không cần biết tổng số giao dịch để tính tỷ số này từ các tỷ lệ đã cho.

### Câu 4: chọn C

Một khách hàng có thể mua trong nhiều tháng. Nếu cộng số khách phân biệt của từng tháng, khách lặp sẽ được đếm nhiều lần, trong khi số khách phân biệt của quý chỉ đếm mỗi khách một lần. Ví dụ tháng 1 có {An,Bình}, tháng 2 có {Bình,Chi}, tháng 3 có {An,Chi}; tổng ba số đếm là 6 nhưng cả quý chỉ có 3 khách. C vì vậy là phương án đúng.

A cộng được khi các khoảng thời gian không giao nhau và doanh thu giữ cùng định nghĩa, đơn vị. B cộng được với giả định mỗi dòng thuộc một tháng duy nhất. D cộng được trong phạm vi và đơn vị đã nêu. Những điều kiện này được ghi trong phương án để tránh một ngoại lệ về đơn vị hoặc phạm vi làm thay câu hỏi.

## Lời giải tự luận đề giữa kỳ

### Câu 5: thống kê mô tả

Mẫu có n=4 quan sát và đã được sắp tăng dần. Trung bình mẫu được xác định bằng tổng các quan sát chia cho số quan sát:
$$\bar x=\frac{1+2+3+8}{4}=\frac{14}{4}=3.5.$$
Vì n là số chẵn, trung vị là trung bình của hai quan sát ở giữa, tức vị trí 2 và 3. Do đó
$$Me=\frac{2+3}{2}=2.5.$$

Để tính phương sai mẫu, trước hết xét các độ lệch khỏi trung bình. Bảng sau thể hiện đầy đủ các thành phần cần cộng:

|Quan sát x|Độ lệch x-3.5|Bình phương độ lệch|
|---|---|---|
|1|-2.5|6.25|
|2|-1.5|2.25|
|3|-0.5|0.25|
|8|4.5|20.25|
|Tổng|0|29|

Theo đúng yêu cầu mẫu số n-1, phương sai là
$$s^2=\frac{\sum_{i=1}^4(x_i-\bar x)^2}{4-1}=\frac{29}{3}\approx9.6667.$$
Nếu dùng mẫu số n thì nhận 7.25; đó là một quy ước mô tả khác, không phải đáp án của phương sai mẫu đang được hỏi. Trung bình và trung vị giữ đơn vị của x, trong khi phương sai có đơn vị bình phương.

Khi mô tả thu nhập lệch phải, trung vị ít nhạy với một vài mức thu nhập rất lớn nên thường biểu thị vị trí trung tâm ổn định hơn trước các giá trị cực trị. Tuy nhiên, trung vị không thể hiện tổng thu nhập và không phản ánh đầy đủ sự thay đổi ở hai đuôi. Nếu một nhóm người rất giàu tăng thu nhập nhưng vẫn nằm phía trên điểm giữa, trung vị có thể giữ nguyên dù mức phân tán và tổng thu nhập đã đổi. Vì vậy nên đọc trung vị cùng các phân vị, trung bình và độ phân tán theo câu hỏi nghiên cứu.

*Phân bổ điểm:* 0.5 cho trung bình và trung vị; 0.5 cho bảng độ lệch, mẫu số và kết quả phương sai; 0.5 cho lợi thế và giới hạn được diễn giải đúng.

### Câu 6: Apriori và đánh giá luật

Đặt năm giao dịch lần lượt là T1=ABC,T2=AB,T3=AC,T4=BC,T5=ABC. Ngưỡng tỷ lệ 0.4 tương ứng số đếm tối thiểu $0.4\times5=2$ giao dịch. Một tập mục được giữ nếu xuất hiện trong ít nhất hai giao dịch.

Ở bước thứ nhất, quét các giao dịch để đếm từng mặt hàng. A có trong T1,T2,T3,T5; B có trong T1,T2,T4,T5; C có trong T1,T3,T4,T5. Vì vậy:

|Tập mục|Số đếm|Support|Kết luận|
|---|---|---|---|
|A|4|0.8|Giữ trong L1|
|B|4|0.8|Giữ trong L1|
|C|4|0.8|Giữ trong L1|

Ta có $L_1=\{\{A\},\{B\},\{C\}\}$. Ghép các tập một phần tử tạo ba ứng viên AB,AC,BC. Mọi tập con một phần tử của các ứng viên đều thuộc L1 nên không ứng viên nào bị tỉa ở bước này. Đếm lại giao dịch cho kết quả:

|Tập mục|Các giao dịch chứa tập|Số đếm|Support|
|---|---|---|---|
|AB|T1,T2,T5|3|0.6|
|AC|T1,T3,T5|3|0.6|
|BC|T1,T4,T5|3|0.6|

Cả ba tập thỏa ngưỡng, do đó $L_2=\{AB,AC,BC\}$. Ở bậc 3 chỉ có ứng viên ABC. Ba tập con bậc 2 là AB,AC,BC đều phổ biến, nên ABC được đem đếm; nó xuất hiện trong T1,T5, có số đếm 2 và support 0.4. Vì vậy $L_3=\{ABC\}$. Không còn ứng viên bậc 4 vì toàn bộ tập mặt hàng chỉ có ba phần tử; thuật toán dừng.

Với luật A→B, vế trái A xuất hiện trong 4 giỏ và cả A,B xuất hiện trong 3 giỏ. Áp lần lượt các định nghĩa:
$$support(A\to B)=support(AB)=\frac35=0.6,$$
$$confidence(A\to B)=\frac{support(AB)}{support(A)}=\frac{3/5}{4/5}=\frac34=0.75,$$
$$lift(A\to B)=\frac{0.75}{0.8}=0.9375.$$
Như vậy, trong nhóm mua A có 75% giỏ chứa B, thấp hơn tỷ lệ nền 80% của B; luật không cho thấy liên hệ dương theo lift dù confidence đạt 0.75.

ABC là maximal frequent itemset duy nhất, vì nó phổ biến và không có tập chứa thực sự nào còn phổ biến. Các tập A,B,C và các cặp đều có tập chứa phổ biến nên không maximal. Nếu chỉ lưu ABC cùng số đếm 2, không thể suy ra chính xác số đếm AB là 3: một cơ sở dữ liệu khác có thể giữ số đếm ABC=2 nhưng thêm/bớt giỏ AB. Vì thế maximal patterns nén thông tin về sự tồn tại các tập phổ biến nhưng không giữ đủ mọi support để tính tùy ý các luật. Closed patterns được thiết kế để giữ thông tin support tốt hơn theo quan hệ closure.

*Phân bổ điểm:* 1 điểm cho các level và số đếm; 0.75 cho ba phép đo cùng diễn giải; 0.25 cho maximal và giới hạn lưu trữ.

### Câu 7: nối fact với dimension có lịch sử

Grain của fact là một dòng hàng giao dịch, nên sau khi bổ sung thuộc tính khách, mỗi dòng fact vẫn phải tương ứng đúng một dòng hàng ban đầu. Việc dimension có hai dòng cùng Customer ID cho thấy ID nghiệp vụ không còn là khóa duy nhất của toàn bảng dimension. Nếu nối chỉ theo ID, một dòng fact có thể khớp cả hai phiên bản, làm nhân đôi số dòng và tổng các measure như Sales.

Xét ví dụ giả định: khách C1 có hai giao dịch 100 và 200, tổng 300; dimension có phiên bản địa chỉ cũ và mới. Phép nối theo C1 đơn thuần tạo bốn dòng thay vì hai, khiến tổng sau nối thành 600. Đó là hậu quả cardinality của phép nối, không phải doanh thu tăng thật. Loại trùng kết quả sau nối cũng không giải quyết đúng bài toán vì các thuộc tính phiên bản có thể khác và cần được giữ theo thời điểm.

Một thiết kế phù hợp là dimension lịch sử kiểu 2: mỗi phiên bản có surrogate key riêng, Customer ID, valid_from và valid_to. Fact có transaction_date. Khi tạo khóa dimension cho fact, tìm phiên bản thỏa đồng thời
$$CustomerID_{fact}=CustomerID_{dim},$$
$$valid\_from\le transaction\_date<valid\_to.$$
Quy ước khoảng nửa mở giúp thời điểm biên chỉ thuộc một phiên bản. Sau khi xác định phiên bản đúng, fact lưu surrogate key và nối many-to-one theo khóa đó. Với phiên bản đang hiệu lực không có ngày kết thúc, cần một quy ước rõ như valid_to vô hạn về mặt logic hoặc điều kiện kiểm tra NULL riêng.

Trước nối, phải xác nhận các khoảng hiệu lực của cùng khách không chồng lấn và khóa phiên bản là duy nhất. Sau nối, kiểm tra mỗi fact có đúng một match, số dòng không đổi và tổng Sales của cùng phạm vi được bảo toàn. Nếu không tìm được phiên bản, ghi nhận ngoại lệ hoặc dùng một dòng “không xác định” theo chính sách; không âm thầm làm mất fact bằng inner join. Bảo toàn tổng là kiểm tra cần thiết, nhưng vẫn cần kiểm tra nội dung phiên bản để biết thuộc tính đã nối đúng thời điểm.

*Phân bổ điểm:* 0.5 cho phân tích nhân bản; 0.5 cho thiết kế khóa và hiệu lực; 0.5 cho điều kiện kiểm tra và xử lý không khớp.

### Câu 8: thiết kế lại quy trình đánh giá

Quy trình đã cho chia test quá muộn. Trung bình dùng điền thiếu và các tham số chuẩn hóa đều được học từ toàn bảng trước khi chia; vì vậy dữ liệu test đã ảnh hưởng đến biểu diễn mà mô hình được học. Bước chọn 10 biến theo tương quan với y còn dùng trực tiếp nhãn test để quyết định biến nào được giữ. Đây là rò rỉ mạnh hơn việc chỉ nhìn phân phối feature. Đánh giá chéo thực hiện sau đó trên train không thể xóa thông tin đã bị đưa vào từ các bước trước.

Ngoài rò rỉ, chia ngẫu nhiên có thể không đúng đơn vị tổng quát hóa. Nếu một khách có nhiều dòng và mục tiêu là dự đoán khách mới, cùng khách xuất hiện ở train và test làm mô hình được đánh giá trên các thực thể đã phần nào thấy trước. Nếu mục tiêu là dự báo tương lai, random split có thể đưa quan sát tương lai vào train. Vì vậy cần xác định đối tượng mới là dòng mới, khách mới hay thời kỳ mới trước khi lựa chọn splitter.

Quy trình thay thế bắt đầu bằng kiểm tra schema và quy tắc dữ liệu có tính nghiệp vụ, sau đó lập test độc lập đúng mục tiêu. Với khách mới, tách theo Customer ID; với tương lai, tách theo thời gian; nếu đồng thời cần cả hai điều kiện thì phải thiết kế phép chia kết hợp. Tập test được giữ riêng từ đây, không tham gia học trung bình, chuẩn hóa, chọn biến hoặc siêu tham số.

Trên phần train, dựng Pipeline theo thứ tự imputer, scaler nếu cần, feature selector và classifier. Mỗi lượt CV sẽ fit cả chuỗi trên phần train nội bộ rồi transform/predict phần validation nội bộ. Nếu chọn số biến hoặc độ mạnh điều chuẩn, đặt chúng trong inner search với một metric được xác định trước. Các phép chia CV cũng phải giữ điều kiện nhóm hoặc thời gian đã chọn; không chỉ test cuối mới tách nhóm còn CV lại trộn khách.

Sau khi chọn cấu hình bằng CV train, fit lại pipeline trên toàn train, rồi transform và dự đoán test đúng một lần cho báo cáo cuối. Đối chiếu baseline, báo metric phù hợp imbalance và phân tích lỗi. Không tiếp tục sửa cấu hình theo test mà vẫn gọi score đó là đánh giá độc lập. Nếu test đã được sử dụng nhiều lần để phát triển, cần công bố giới hạn hoặc bổ sung một tập kiểm tra mới.

*Phân bổ điểm:* 1 điểm cho các nguồn rò rỉ; 1.5 cho trình tự đúng, pipeline và lựa chọn trong train; 0.5 cho đơn vị nhóm/thời gian và giới hạn của test đã dùng lại.


## Đề cuối kỳ A

### Phần trắc nghiệm: 2 điểm

**Câu 1 (0.5 điểm).** So với mô hình logistic tuyến tính trên hai đầu vào gốc, thành phần nào cho phép một mạng MLP biểu diễn ranh giới phân tách XOR?

A. Chỉ tăng số vòng lặp của cùng mô hình tuyến tính.

B. Thêm lớp ẩn có hàm kích hoạt phi tuyến với cấu trúc và tham số phù hợp.

C. Xáo trộn thứ tự các mẫu test.

D. Báo accuracy thay cho recall.

**Câu 2 (0.5 điểm).** DBSCAN cho một cụm không rỗng và một số điểm noise. Nếu bỏ noise và chỉ còn một cụm, silhouette trên phần còn lại:

A. Luôn bằng 1.

B. Luôn bằng 0.

C. Không xác định theo điều kiện thông thường của silhouette.

D. Có thể được làm hợp lệ bằng cách tùy ý coi mỗi điểm noise là một cụm để tăng score.

**Câu 3 (0.5 điểm).** Phát biểu nào đúng?

A. Membership của fuzzy c-means luôn là xác suất hậu nghiệm của GMM.

B. GMM tính responsibility từ mật độ của các thành phần và trọng số trộn.

C. EM luôn tìm nghiệm tối ưu toàn cục, không phụ thuộc khởi tạo.

D. BIC thấp nhất chứng minh đã tìm đúng số phân khúc khách hàng thật.

**Câu 4 (0.5 điểm).** Khi hai kết quả phân cụm chỉ khác tên nhãn, ví dụ cụm 0 và cụm 1 bị đổi tên cho nhau, chỉ số phù hợp để so sánh hai phân hoạch là:

A. Accuracy khi so trực tiếp các số nhãn thô.

B. MAE giữa các số nhãn.

C. Adjusted Rand Index (ARI).

D. R² của các số nhãn.

### Phần tự luận và tính toán: 5 điểm

**Câu 5 (1.5 điểm).** Có TP=8,FP=2,FN=4,TN=86. Tính accuracy, precision, recall và F1. Nếu chi phí một FN gấp 5 lần một FP, cần cân nhắc những gì ngoài accuracy?

**Câu 6 (2 điểm).** Cho sáu điểm (0,0),(0,2),(2,0),(8,8),(8,10),(10,8), hai tâm ban đầu (0,0) và (8,8). Làm một vòng gán/cập nhật k-means, tính SSE sau cập nhật và kiểm tra điều kiện dừng ở vòng kế tiếp. Giải thích vì sao SSE không tăng không bảo đảm nghiệm tối ưu toàn cục.

**Câu 7 (1.5 điểm).** Một nút cây có tỷ lệ hai lớp là 0.75 và 0.25. Tính Gini và entropy theo log cơ số 2. Vì sao chia mỗi ID thành một lá riêng có nguy cơ quá khớp? Nêu cách kiểm soát phù hợp.

### Phần phân tích thiết kế: 3 điểm

**Câu 8 (3 điểm).** Một người chuẩn hóa và fit PCA trên toàn wine, chọn k theo ARI với nhãn thật, thử nhiều eps đến khi đạt silhouette test cao, rồi kết luận “đã tìm được phân khúc khách hàng thật”. Hãy phân tích ít nhất bốn lỗi hoặc giới hạn, trình bày một thiết kế phân cụm hợp lý và nêu bằng chứng cần có trước quyết định marketing.

## Lời giải trắc nghiệm đề cuối kỳ A

### Câu 1: chọn B

XOR gán cùng một nhãn cho (0,0),(1,1) và nhãn còn lại cho (0,1),(1,0), hoặc ngược lại. Không tồn tại một đường thẳng duy nhất trong không gian hai đầu vào gốc phân tách đúng hai cặp này. Lớp ẩn có kích hoạt phi tuyến tạo biểu diễn mới mà lớp đầu ra có thể kết hợp để biểu diễn XOR. Vì vậy B là phương án đúng; điều kiện “cấu trúc và tham số phù hợp” tránh hiểu rằng bất kỳ mạng thêm lớp nào cũng tự học thành công.

A sai vì tăng số vòng tối ưu không mở rộng lớp hàm tuyến tính đang xét. C chỉ thay thứ tự đánh giá, không thay ranh giới của mô hình. D thay phép đo, không thay dự đoán hoặc khả năng biểu diễn. Một lựa chọn khác có thể là thêm đặc trưng phi tuyến thủ công cho logistic, nhưng đó không còn là mô hình trên hai đầu vào gốc đúng như đề bài.

### Câu 2: chọn C

Silhouette của một điểm cần a(i), khoảng cách trung bình trong cụm, và b(i), khoảng cách trung bình nhỏ nhất tới một cụm khác. Khi chỉ có một cụm, không tồn tại cụm khác để xác định b(i). Do đó silhouette thông thường không xác định trên phần dữ liệu này và C đúng.

A và B gán một con số không được suy ra từ định nghĩa. D thay đổi tùy tiện phân hoạch để tạo một metric có vẻ hợp lệ; các điểm noise không đương nhiên là những cụm singleton được thuật toán xác nhận. Báo cáo đúng cần nêu số cụm, tỷ lệ noise và lý do silhouette không tính được, sau đó xem lại eps, biểu diễn hoặc tiêu chí đánh giá theo mục tiêu.

### Câu 3: chọn B

Trong GMM, responsibility của thành phần k đối với điểm i là
$$r_{ik}=\frac{\pi_k\mathcal N(x_i\mid\mu_k,\Sigma_k)}{\sum_l\pi_l\mathcal N(x_i\mid\mu_l,\Sigma_l)}.$$
Tử số kết hợp trọng số trộn với mật độ có điều kiện; mẫu số chuẩn hóa để tổng responsibility của một điểm bằng 1. Vì vậy B mô tả đúng cơ chế.

A sai vì fuzzy c-means tối ưu mục tiêu membership theo khoảng cách và hệ số m, không mặc định một mô hình sinh Gaussian. C sai vì EM có thể hội tụ đến nghiệm cục bộ và phụ thuộc khởi tạo; covariance suy biến cũng cần được kiểm soát. D sai vì BIC so mô hình theo một tiêu chí thông tin dưới các giả định, không xác lập số phân khúc nghiệp vụ như một sự thật độc lập với feature và mô hình.

### Câu 4: chọn C

ARI so sánh việc các cặp đối tượng có cùng cụm hay khác cụm trong hai phân hoạch và điều chỉnh theo mức đồng thuận do ngẫu nhiên theo mô hình của chỉ số. Vì nó xét quan hệ cùng/khác cụm, đổi tên nhãn không làm kết quả thay đổi. Hai phân hoạch giống nhau chỉ khác tên cụm cho ARI bằng 1, nên chọn C.

A sai vì so nhãn số trực tiếp có thể cho accuracy bằng 0 sau một hoán vị hoàn toàn đúng. B và D coi tên cụm là số có khoảng cách hoặc ý nghĩa tuyến tính, trong khi tên chỉ là mã danh nghĩa. Khi một phân hoạch dùng nhãn thật làm đối chiếu, ARI là đánh giá ngoại tại; nếu nhãn đã được dùng để chọn k, cần công bố rằng việc đánh giá đó không còn độc lập với lựa chọn.

## Lời giải tự luận đề cuối kỳ A

### Câu 5: độ chính xác và chi phí sai lầm

Tổng số quan sát là $n=TP+FP+FN+TN=8+2+4+86=100$. Độ chính xác phân loại là tỷ lệ dự đoán đúng:
$$accuracy=\frac{TP+TN}{n}=\frac{8+86}{100}=0.94.$$
Precision trả lời trong các dự đoán dương có bao nhiêu dự đoán đúng, còn recall trả lời trong các dương thật có bao nhiêu được phát hiện. Do đó
$$precision=\frac{TP}{TP+FP}=\frac8{10}=0.8,$$
$$recall=\frac{TP}{TP+FN}=\frac8{12}=\frac23\approx0.6667.$$
F1 là trung bình điều hòa của hai tỷ lệ trên, hoặc được tính trực tiếp từ các số đếm:
$$F_1=\frac{2TP}{2TP+FP+FN}=\frac{16}{16+2+4}=\frac8{11}\approx0.7273.$$

Mặc dù accuracy đạt 94%, mô hình vẫn bỏ sót 4 trong 12 dương thật, tức một phần ba các trường hợp cần phát hiện. Accuracy bị chi phối bởi 86 âm đúng nên chưa biểu đạt đầy đủ hậu quả của bỏ sót. Nếu đặt chi phí FP=1 đơn vị và FN=5 đơn vị theo đề bài, tổng chi phí sai lầm quan sát của dự đoán hiện tại là
$$Cost=1\times FP+5\times FN=2+20=22\text{ đơn vị chi phí}.$$
Đây là chi phí của bộ dự đoán hiện tại, không cho biết ngưỡng nào tối ưu vì chưa có score của từng điểm ở các ngưỡng khác.

Để chọn ngưỡng, cần sử dụng score trên validation và đánh giá tổng chi phí cùng số lượng cảnh báo phải xử lý. Nếu score là xác suất hậu nghiệm đã hiệu chuẩn, chỉ có hai loại chi phí đã nêu và không có chi phí bổ sung, so tổn thất kỳ vọng cho thấy ngưỡng lý thuyết là $1/(1+5)=1/6$. Những điều kiện đó không được mặc định cho mọi score, đặc biệt decision_function của SVM. Ngưỡng phải được chọn trước đánh giá test cuối; giảm ngưỡng thường tăng recall nhưng cũng có thể tăng FP và khối lượng rà soát.

*Phân bổ điểm:* 1 điểm cho bốn phép đo và mẫu số; 0.5 cho diễn giải chi phí, điều kiện của ngưỡng và lựa chọn trên validation.

### Câu 6: một vòng k-means và vết hội tụ

Gọi hai tâm ban đầu là $\mu_1^{(0)}=(0,0)$ và $\mu_2^{(0)}=(8,8)$. Trong bước gán, có thể dùng khoảng cách bình phương vì phép căn không làm đổi thứ tự gần xa. Ta tính:

|Điểm|Khoảng cách bình phương tới tâm 1|Khoảng cách bình phương tới tâm 2|Cụm được gán|
|---|---|---|---|
|(0,0)|0|128|1|
|(0,2)|4|100|1|
|(2,0)|4|100|1|
|(8,8)|128|0|2|
|(8,10)|164|4|2|
|(10,8)|164|4|2|

Không có trường hợp hòa. Như vậy $C_1=\{(0,0),(0,2),(2,0)\}$ và $C_2=\{(8,8),(8,10),(10,8)\}$. Bước cập nhật lấy trung bình từng tọa độ:
$$\mu_1^{(1)}=\left(\frac{0+0+2}{3},\frac{0+2+0}{3}\right)=\left(\frac23,\frac23\right),$$
$$\mu_2^{(1)}=\left(\frac{8+8+10}{3},\frac{8+10+8}{3}\right)=\left(\frac{26}{3},\frac{26}{3}\right).$$

Để tính SSE sau cập nhật, xét từng điểm với tâm mới của cụm đã gán:

|Điểm|Bình phương khoảng cách tới tâm mới của cụm|
|---|---|
|(0,0)|8/9|
|(0,2)|20/9|
|(2,0)|20/9|
|(8,8)|8/9|
|(8,10)|20/9|
|(10,8)|20/9|

Mỗi cụm đóng góp $(8+20+20)/9=16/3$, do đó
$$SSE^{(1)}=\frac{16}{3}+\frac{16}{3}=\frac{32}{3}\approx10.6667.$$
Trước cập nhật, tổng khoảng cách bình phương theo phép gán ở bảng đầu là 16, nên mục tiêu đã giảm. Khi gán lại theo hai tâm mới, ba điểm ở mỗi nhóm vẫn gần tâm của nhóm đó hơn tâm còn lại. Phân hoạch không đổi, nên trung bình các nhóm cũng không đổi; thuật toán đạt điểm dừng cho khởi tạo này.

Về lập luận tổng quát, bước gán tối ưu nhãn khi giữ tâm cố định; bước trung bình tối ưu tâm khi giữ nhãn cố định. Vì vậy hai bước không làm SSE tăng. Tuy nhiên, bài toán chung đồng thời theo nhãn và tâm không lồi; một điểm dừng của luân phiên tối ưu từng phần chưa chắc là nghiệm nhỏ nhất trên mọi phân hoạch. Nhiều khởi tạo hoặc k-means++ giúp giảm rủi ro nghiệm kém nhưng không thay chứng minh tối ưu toàn cục. Phép đối chiếu trong LAB-KMEANS xác nhận nghiệm của ví dụ, không biến kết quả này thành định lý cho mọi dữ liệu.

*Phân bổ điểm:* 1 điểm cho gán và tâm mới; 0.5 cho SSE với các thành phần; 0.5 cho điều kiện dừng và phân biệt tối ưu từng phần với toàn cục.

### Câu 7: độ hỗn tạp và kiểm soát quá khớp

Đặt $p_1=0.75,p_2=0.25$. Hai tỷ lệ không âm và có tổng 1 nên có thể dùng trực tiếp các công thức độ hỗn tạp. Gini được tính bằng
$$G=1-(p_1^2+p_2^2)=1-(0.75^2+0.25^2)=1-0.625=0.375.$$
Entropy với log cơ số 2 là
$$H=-0.75\log_2(0.75)-0.25\log_2(0.25).$$
Vì $\log_2(0.75)\approx-0.4150375$ và $\log_2(0.25)=-2$, ta có
$$H\approx0.3112781+0.5=0.8112781\text{ bit}.$$
Hai chỉ số cho thấy nút chưa thuần nhất; entropy nhỏ hơn cực đại 1 bit của hai lớp cân bằng. Giá trị Gini không có đơn vị bit và không nên so về độ lớn trực tiếp với entropy như hai phép đo cùng thang.

Nếu tách mỗi ID vào một lá riêng và mỗi ID chỉ xuất hiện một dòng, mọi lá đều thuần nên lỗi huấn luyện có thể bằng 0. Tuy nhiên, ID thường không mang một quy tắc dự đoán có ý nghĩa cho đối tượng mới. Mô hình đang ghi nhớ từng dòng hơn là học cấu trúc có thể tổng quát hóa. Hơn nữa, một lá rất ít mẫu cho ước lượng xác suất kém ổn định.

Để kiểm soát, trước hết quyết định ID có vai trò nghiệp vụ nào ngoài khóa định danh; không đưa vào model chỉ vì nó là một cột sẵn có. Giới hạn độ sâu, số mẫu tối thiểu ở lá hoặc pruning có thể giảm độ phức tạp. Mức giới hạn phải chọn bằng validation/CV phù hợp với khách mới hoặc thời gian mới. Nếu cùng ID xuất hiện ở cả train và test trong bài toán khách mới, ngay cả một cây được cắt tỉa cũng có thể được đánh giá quá lạc quan.

*Phân bổ điểm:* 1 điểm cho hai chỉ số với các bước tính; 0.5 cho cơ chế quá khớp và cách kiểm soát đúng thiết kế.

### Câu 8: diễn giải một kết quả phân cụm

Trước hết cần tách mục tiêu mô tả với mục tiêu đánh giá khả năng áp dụng cho dữ liệu mới. Fit scaler và PCA trên toàn wine không tự là lỗi nếu chỉ mô tả bộ dữ liệu đang có. Tuy nhiên, nếu sau đó gọi một phần dữ liệu là test độc lập để đánh giá quy trình, phần test đã tham gia học trung bình, thang đo và hướng chiếu. Khi ấy tuyên bố độc lập không còn đúng. Việc này phải được xác định theo phát biểu nghiên cứu, không chấm máy móc rằng mọi PCA toàn dữ liệu đều sai.

Thứ hai, ARI với nhãn thật là một độ đo ngoại tại. Nếu dùng chính ARI đó để chọn k rồi báo nó như bằng chứng xác nhận độc lập, kết quả đã tham gia lựa chọn mô hình. Thứ ba, thử nhiều eps theo silhouette trên test biến test thành validation; không thể giữ cách gọi test cuối như chưa sử dụng. Thứ tư, silhouette chỉ phản ánh tiêu chí gọn và tách dưới khoảng cách đã chọn; nếu loại noise, phải công bố tỷ lệ bị loại và số cụm còn lại. Nó không chứng minh một phân khúc có ích cho quyết định kinh doanh.

Giới hạn tiếp theo nằm ở dữ liệu và ngoại suy. Wine là dữ liệu đối chiếu về mẫu rượu, không phải bảng khách hàng. Dù phân cụm trùng nhãn rượu tốt, điều đó không xác nhận cấu trúc khách hàng hoặc hiệu quả marketing. Nhãn cụm cũng không có ý nghĩa “cao cấp”, “rời bỏ” hay “có lợi nhuận” cho đến khi xem đặc trưng và có căn cứ nghiệp vụ. Vì vậy kết luận được trích trong đề vượt quá bằng chứng quan sát.

Một thiết kế hợp lý bắt đầu bằng xác định khách và thời điểm chốt đặc trưng, lựa chọn các biến phản ánh hành vi cần phân nhóm, rồi xử lý thiếu và chuẩn hóa có giải thích. Tiếp theo chọn các họ thuật toán theo hình học và mục tiêu: k-means cho nhóm gần dạng cầu, density-based cho cấu trúc phi lồi có noise, hoặc GMM khi muốn membership theo mô hình xác suất. Chọn k/eps bằng tiêu chí đã định, độ ổn định và phần dữ liệu phát triển, không tùy ý tối ưu một score test.

Sau khi có phân hoạch, trình bày cỡ cụm, profile theo biến gốc, độ nhạy theo seed/lấy mẫu/tham số và các nhóm quá nhỏ hoặc noise. Nếu muốn gán khách mới, cần quy tắc gán và đánh giá trên dữ liệu sau thời điểm phát triển; các thuật toán như DBSCAN không tự có cùng giao diện predict cho điểm mới như k-means. Có nhãn bên ngoài chưa dùng để phát triển thì có thể bổ sung đánh giá ngoại tại, nhưng nhãn đó phải đúng ngữ cảnh khách hàng.

Trước quyết định marketing, cần bằng chứng rằng mỗi nhóm dẫn tới một hành động khác có cơ sở, quy mô nhóm đủ dùng và nhóm ổn định theo khoảng thời gian quan tâm. Để kết luận một chính sách theo cụm làm tăng kết quả, cần thí nghiệm hoặc thiết kế đánh giá tác động riêng. Phân cụm, profile và silhouette chỉ hỗ trợ xây giả thuyết; chúng không trực tiếp ước lượng tác động nhân quả của chiến dịch.

*Phân bổ điểm:* 1.5 cho ít nhất bốn lỗi/giới hạn có điều kiện đúng; 1 cho quy trình thay thế; 0.5 cho bằng chứng nghiệp vụ và giới hạn suy luận.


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
