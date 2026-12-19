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
