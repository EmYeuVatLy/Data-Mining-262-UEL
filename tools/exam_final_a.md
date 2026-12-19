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
