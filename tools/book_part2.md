# Tiền xử lý và giảm chiều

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

Các phép biến đổi được học trong từng phần chia CV. Một bước “không dùng y” như PCA vẫn có thể rò rỉ thông tin nếu fit trên tập kiểm tra vì nó đã nhìn phân phối tập kiểm tra. Ngược lại, kiểm tra schema và quy tắc parse không học từ dữ liệu có thể áp trước split. Phân biệt rõ kiểm toán đầu vào với học tham số; pipeline giúp thực thi kỷ luật này [@sklearn].

## Đặc trưng selection, PCA và SVD

Filter chọn theo statistic như phương sai, mutual information, chi-square; wrapper dùng hiệu năng của mô hình trên các tập con; embedded học chọn trong mục tiêu như Lasso. Chi-square đặc trưng selection của thư viện thường yêu cầu giá trị không âm, không áp trên z-score âm rồi bỏ warning. Tìm tập con trên toàn dữ liệu rồi CV mô hình là rò rỉ thông tin trong bước chọn đặc trưng; phải lồng bước chọn trong CV.

PCA giải $\max_{\|v\|=1}v^TSv$. Lagrange cho $Sv=\lambda v$, nên hướng tối đa là vector riêng lớn nhất. Các hướng tiếp theo vuông góc với các hướng đã chọn và giữ lại nhiều phương sai nhất trong phần còn lại. Với dữ liệu centered, chiếu $Z=XV_k$, tái tạo $\hat X=ZV_k^T$, sai số bình phương nhỏ nhất trong các xấp xỉ hạng k. Chuẩn hóa trước PCA tùy mục tiêu: giữ phương sai theo đơn vị thật hoặc so biến trên cùng thang đo.

Ví dụ ba điểm (1,1),(2,2),(3,3), tâm=(2,2), hiệp phương sai=[[1,1],[1,1]]. Trị riêng 2 và 0, hướng chính $(1,1)/\sqrt2$. Tọa độ chiếu là $(-\sqrt2,0,\sqrt2)$, giữ một thành phần tái tạo chính xác. Hướng $(-1,-1)/\sqrt2$ cũng đúng với điểm chiếu đổi dấu. LAB-PCA kiểm tra trị riêng bằng cả SVD và sklearn trên wine.

TruncatedSVD thường dùng cho thưa TF-IDF mà không center vì centering làm đặc hóa. Do không center, mục tiêu khác PCA centered. Lấy mẫu, aggregation, histogram, wavelet và mô hình tham số là các cách giảm dữ liệu khác. Haar wavelet trên cặp (a,b) dùng trung bình/hiệu chuẩn hóa $(a+b)/\sqrt2,(a-b)/\sqrt2$; bỏ coefficient nhỏ tạo xấp xỉ có mất thông tin. Không gọi mọi phép nén là giữ nguyên mọi cấu trúc khai phá.

## Bài tập có lời giải

Với tập huấn luyện min=10,max=20, tập kiểm tra x=25, MinMax cho 1.5, không là lỗi tính toán. Với một cột hằng, độ lệch chuẩn 0; cần quy tắc thư viện hoặc loại cột, không chia 0. Bài lỗi: thang đo toàn bảng rồi tập huấn luyện/tập kiểm tra split, CV vẫn bị rò rỉ thông tin. Bài vận dụng: trong LAB-PREP thay median bằng mean và so MAE theo cùng split; đây là so giả thuyết trên tập thẩm định, không lặp lựa chọn siêu tham số vô hạn trên tập kiểm tra.

# Kho dữ liệu, cube và tổng quát hóa

## Kho dữ liệu và mô hình đa chiều

Warehouse là kho tích hợp hướng chủ đề, có lịch sử và được tổ chức phục vụ phân tích. OLTP tối ưu giao dịch ngắn, cập nhật và tính toàn vẹn; OLAP tối ưu đọc, tổng hợp, nhiều chiều và lịch sử. ETL biến đổi trước khi nạp; ELT nạp trước rồi biến đổi trong nền lưu trữ/tính toán. ELT không chỉ dành cho data lake và ETL không tự bảo đảm sạch; đây là lựa chọn kiến trúc và quản trị.

Star schema có fact ở trung tâm và dimension tương đối phẳng. Snowflake chuẩn hóa dimension thành nhiều bảng; fact constellation có nhiều fact chia sẻ dimension. Grain phải được xác định trước measures: một dòng hóa đơn khác một đơn hàng; inventory theo ngày là bản dữ liệu cố định khác luồng sales. Conformed dimensions cho phép so chéo fact có cùng định nghĩa thời gian/sản phẩm.

Measure additive cộng được trên mọi chiều phù hợp, ví dụ số lượng dòng hàng; semi-additive như tồn kho không cộng theo thời gian; non-additive như distinct customer hoặc margin cần tính từ thành phần. AVG là algebraic vì giữ sum/số đếm; median là holistic trong thiết kế tổng hợp chính xác tổng quát. Average of averages chỉ đúng khi trọng số bằng nhau hoặc đã dùng trọng số.

Ví dụ cửa hàng A có hai đơn 100 và 200, B có một đơn 900. Trung bình chung=1200/3=400, không phải (150+900)/2=525. Một cuboid chỉ giữ AVG mà mất Số đếm không thể roll-up chính xác khi nhóm khác cỡ. LAB-OLAP bảo toàn Sales qua ETL rồi truy vấn SQL theo year/region/category.

## Các thao tác OLAP và triển khai

Roll-up tăng cấp tổng hợp, ví dụ ngày→tháng→năm; drill-down làm ngược nếu giữ chi tiết; slice cố định một chiều; dice chọn một vùng nhiều điều kiện; pivot đổi cách trình bày trục. Drill-through mở bản ghi chi tiết từ ô tổng hợp khác drill-down theo hierarchy. Những thao tác này do người dùng chọn chiều/mức, trong khi khai phá tìm mẫu tự động có thể chạy trên cube hoặc bảng.

ROLAP dùng quan hệ và SQL, MOLAP lưu cấu trúc đa chiều, HOLAP kết hợp. Materialize full cube giảm latency truy vấn nhưng tăng lưu trữ/cập nhật; partial materialization chọn cuboid theo workload; no materialization tính khi cần. Bitmap index phù hợp một số cột số giá trị phân biệt thấp và tác vụ đọc, nhưng chi phí cập nhật và đặc điểm engine ảnh hưởng lựa chọn. Không thể suy kết luận hiệu năng chỉ từ tên kiến trúc.

Với d chiều, lattice có $2^d$ tập chiều, nhưng tổng số ô thực phụ thuộc số giá trị phân biệt, mức độ thưa và số dòng. Full cube 10 chiều có 1024 cuboid, không có nghĩa chỉ 1024 ô. Iceberg cube chỉ giữ ô vượt ngưỡng aggregate. Khi aggregate là số đếm không âm, nếu một ô chi tiết đủ điều kiện thì ô tổng quát cha cũng đủ; số đếm của ô con không vượt cha, nhờ đó có thể prune. Với SUM có số âm, tính phản đơn điệu mong muốn có thể không giữ.

## BUC, MultiWay, Star-Cubing và query nâng cao

MultiWay aggregation chia mảng thành chunk và phối hợp tính nhiều chiều để tái sử dụng kết quả; hữu ích khi cấu trúc mảng/độ đặc phù hợp. BUC duyệt phân hoạch top-down trên tập chiều, chia theo giá trị, kiểm tra ngưỡng rồi đệ quy; hữu ích cho iceberg thưa. Star-Cubing kết hợp chia sẻ cây, star reduction và aggregation nhằm giảm trùng tính. Đây là các chiến lược thực thi, không phải chỉ các vòng groupby có tên khác [@han, ch. 5].

Minh họa BUC: ba dòng (N,A),(N,A),(S,B), minsup=2. Ô N count2 được mở rộng và giữ (N,A) count2; nhánh S count1 bị prune. Apex count3 và các tổng theo Category phải được xét trong quá trình duyệt đầy đủ, không bị mất chỉ vì duyệt Region trước. Một demo chỉ lọc groupby full detail không tạo đủ iceberg cube các tập chiều.

Shell fragments tiền tính trên các nhóm ít chiều để trả truy vấn subspace, tránh full cube. Lấy mẫu cube ước lượng aggregate kèm bất định, không chính xác như full scan. Discovery-driven analysis dùng độ lệch khỏi kỳ vọng theo nhiều đường drill-down; phần dư lớn gợi nơi cần xem, không tự là bằng chứng sai phạm. Ranking cube hỗ trợ top-k theo measure; tiêu chuẩn tie và workload phải rõ.

## Attribute-oriented induction và so sánh lớp

Concept hierarchy tổng quát hóa city→region→country hoặc age→age band. AOI bỏ thuộc tính không thể tổng quát hữu ích, nâng mức thuộc tính nhiều giá trị, gộp các tuple giống sau tổng quát và tích lũy trọng số. Ngưỡng số giá trị và số dòng kiểm soát độ gọn nhưng phải cân bằng khả năng diễn giải. Quy tắc mức cao có thể che nhóm nhỏ khác biệt.

Đặc trưng hóa mô tả một lớp mục tiêu; discrimination so lớp mục tiêu với lớp đối chiếu bằng cùng cấp khái niệm và mẫu số. Ví dụ 60% nhóm Consumer ở vùng West không có nghĩa 60% khách West là Consumer: hai xác suất có điều kiện đảo chiều. LAB-AOI tính within-segment share bằng `transform('sum')` để mẫu số khớp câu hỏi. Cần ghi đang đếm dòng, khách hay doanh thu.

## Bài tập và lời giải

Bài 1: ba chiều có bao nhiêu cuboid? 8, gồm apex, ba 1D, ba 2D và một 3D. Bài 2: tổng inventory cuối tháng 10 cộng tháng 11 có nghĩa gì? Không là tồn kho cuối quý; measure semi-additive cần chọn thời điểm hoặc trung bình thời gian phù hợp. Bài lỗi: dimension Product ID không duy nhất và join làm tăng tổng. Phải xác định phiên bản, composite key hoặc làm sạch có quy tắc, không dùng `drop_duplicates` tùy tiện. Vận dụng: trong LAB-OLAP viết slice Region=West và roll-up theo year, kiểm tra hai cách pandas/SQL khớp.

# Tập mục thường xuyên, luật kết hợp và mẫu nâng cao

## Định nghĩa và các phép đo

Với cơ sở n giao dịch, support của itemset X là $s(X)=|\{t:X\subseteq t\}|/n$. Luật $A\to B$ yêu cầu A,B không giao nhau và A không rỗng. Support luật là $s(A\cup B)$, confidence=$s(A\cup B)/s(A)$, lift=$s(A\cup B)/[s(A)s(B)]$. Confidence có hướng; lift đối xứng với việc đổi A và B trong cặp cố định. Luật không diễn đạt thứ tự mua hoặc quan hệ nhân quả.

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

## Closed, maximal, Eclat và constraint-based mining

Closed itemset không có tập chứa cùng support; maximal không có tập chứa phổ biến. Maximal nén hơn nhưng mất support các tập con; closed giữ đủ thông tin support của các tập con phổ biến qua closure. Trong ví dụ, ABC maximal; các tập đơn và cặp vẫn closed vì số đếm khác tập chứa. Không dùng maximal patterns thay toàn bộ support table khi cần tính mọi confidence.

Eclat lưu vertical transaction ID sets; số đếm(X∪Y)=|T(X)∩T(Y)|. Ví dụ T(A)={1,2,3,5}, T(B)={1,2,4,5}; giao là {1,2,5}. Vertical representation đổi scan giao dịch sang giao tập; hiệu quả phụ thuộc mật độ, cách nén và độ dài danh sách. Diffsets lưu phần chênh để giảm bộ nhớ trong một số trường hợp.

Ràng buộc monotone như “chứa ít nhất một item nhóm dairy” khi đã đúng thì tập chứa vẫn đúng; anti-monotone như “tổng giá không âm không vượt ngân sách” có thể prune các tập chứa khi vượt; succinct như chỉ chọn item giá dưới một mức có thể lọc sớm; convertible constraints trở nên có tính monotone dưới thứ tự phù hợp. Không phải mọi điều kiện đều đẩy vào đầu pipeline an toàn: “average price≥a” không anti-monotone tổng quát vì thêm item đắt có thể sửa lại.

Multilevel mining dùng taxonomy, có thể cần minsup khác từng cấp; multidimensional rules trộn thuộc tính như age band và loại hàng, phải rời rạc hóa tập huấn luyện nếu phục vụ dự đoán. Colossal patterns rất dài gây bùng nổ ứng viên; pattern fusion, approximate/compressed mining đánh đổi mục tiêu và độ đầy đủ. Pattern exploration nên dùng interactive filtering, kiểm tra redundancy và tập thẩm định riêng để hạn chế chọn mẫu tình cờ từ hàng triệu luật.

## Bài tập và lời giải

Nếu thêm 100 giỏ rỗng vào ví dụ, confidence A→B giữ 3/4 nhưng support thành 3/105 và lift tăng vì tỷ lệ nền B giảm. Một phép đo nhạy null transactions có thể đổi mạnh dù quan hệ trong nhóm mua A/B giữ nguyên. Bài lỗi: đếm mọi lần lặp của một mặt hàng trong cùng giỏ cho Apriori nhị phân là sai; phải deduplicate trong giỏ. Vận dụng: đổi min_support bakery từ 0.04 thành 0.08, so số pattern và stability; không kết luận doanh thu tăng do luật có lift>1.

# Phân loại: cây, Bayes và hệ luật

## Mục tiêu và mô hình đối chứng

Classification học ánh xạ từ đặc trưng sang nhãn phân loại. Nhãn số nguyên không biến bài toán thành hồi quy. Binary, multiclass và multilabel khác nhau: multiclass mỗi đối tượng một lớp trong nhiều lớp; multilabel có thể nhiều nhãn cùng lúc. Sai số huấn luyện là khả năng khớp dữ liệu học, sai số trên tập kiểm tra ước lượng lỗi trên quần thể và split đã thiết kế. Không có “accuracy của thuật toán” độc lập dữ liệu, pipeline và thiết kế đánh giá.

DummyClassifier dự đoán lớp phổ biến hoặc theo xác suất tiên nghiệm giúp kiểm tra mô hình có thêm giá trị so chiến lược đơn giản. Nếu positive rate 1%, độ chính xác phân loại 99% của mô hình luôn âm có độ bao phủ=0. Chi phí FN/FP và khả năng hành động quyết định độ đo. LAB-CLASS đặt mọi mô hình trên cùng wine tập huấn luyện/tập kiểm tra; LAB-SPAM dùng dữ liệu thật và chọn mô hình theo CV trước tập kiểm tra.

## Cây quyết định và phép chia

Tại nút có tỷ lệ lớp p_c, entropy là $-\sum_c p_c\log_2p_c$, Gini=$1-\sum_c p_c^2$. Information gain là impurity trước trừ tổng impurity con có trọng số số dòng. Gain ratio chia gain cho split information để giảm ưu ái thuộc tính có nhiều nhánh; cần xử lý split information=0 và các heuristic lựa chọn đi kèm của thuật toán gốc. CART tạo split nhị phân; ID3/C4.5 có thiết kế khác [@han, ch. 8].

Ví dụ nhãn (0,0,1,1), entropy=1 và Gini=0.5. Nếu split thành (0,0) và (1,1), cả hai impurity=0 nên gain=1. Nếu split thành (0,1) và (0,1), gain=0. Tạo một nhánh riêng cho mỗi ID sẽ cho impurity tập huấn luyện=0 nhưng không dự đoán tốt người mới; ID không tự là đặc trưng hợp lý chỉ vì gain cao.

Thuật toán đệ quy: chọn split tốt nhất trong đặc trưng/ngưỡng hợp lệ; chia dữ liệu; dừng khi thuần, cỡ nút quá nhỏ, depth đạt giới hạn hoặc không cải thiện; gán phân phối lớp cho lá. Pre-pruning đặt giới hạn sớm; post-pruning xây cây rồi cắt theo trade-off lỗi/độ phức tạp. Cost-complexity pruning của CART tối ưu lỗi cộng alpha số lá; chọn alpha bằng tập thẩm định/CV, không bằng tập kiểm tra.

Cây không cần StandardScaler cho phép chia một chiều đơn điệu, nhưng missing/categorical support phụ thuộc cài đặt. Permutation importance và impurity-based importance khác nhau; impurity importance có thể ưu ái biến nhiều mức. Đường rule từ root tới lá là giải thích cục bộ dễ đọc, không chứng minh quan hệ nhân quả. Nút ít mẫu có xác suất thô và dễ biến động.

## Naive Bayes và các phân phối

Bộ phân loại Bayes chọn lớp có xác suất hậu nghiệm lớn nhất; vì mẫu số giống các lớp, có thể so $\log P(c)+\sum_j\log P(x_j\mid c)$. Dùng log tránh underflow khi nhân nhiều hàm hợp lý nhỏ. GaussianNB giả định từng đặc trưng liên tục có phân phối chuẩn trong lớp; MultinomialNB dùng số đếm hoặc các trọng số không âm theo mô hình multinomial thực hành; BernoulliNB mô hình hóa hiện diện/vắng mặt; CategoricalNB cho thuộc tính rời rạc mã hóa phù hợp.

Phép làm trơn Laplace cộng alpha vào số đếm: với Bernoulli $\theta_{jc}=(N_{jc}+\alpha)/(N_c+2\alpha)$. Ví dụ lớp 0 có ba dòng và đặc trưng thứ nhất xuất hiện 0 lần, alpha=1 cho 1/5, không phải 0. Một query có bit 1 vẫn có giá trị hợp lý dương. Mẫu số multinomial lại dùng tổng số đếm token cộng alpha*V, không dùng N_c+2alpha. Không dùng GaussianNB cho TF-IDF chỉ vì muốn “Bayes”.

Naive Bayes thường có chi phí huấn luyện xấp xỉ O(nd) với biểu diễn ma trận đặc và chi phí dự đoán O(Cd) cho mỗi điểm với C lớp; khi dùng ma trận thưa, chi phí còn phụ thuộc số phần tử khác 0. Giả định độc lập có điều kiện thường không đúng hoàn toàn, nhưng phân loại vẫn có thể hữu ích vì argmax ít nhạy hơn giá trị xác suất hậu nghiệm. Cần calibration riêng nếu dùng xác suất để tính chi phí, không gọi xác suất thô là rủi ro đã được xác nhận.

## Bayesian belief networks

DAG thể hiện factorization $P(X_1,\ldots,X_d)=\prod_j P(X_j\mid Pa_j)$. Không có cạnh không đồng nghĩa độc lập biên; cấu trúc chain, fork và collider có quy tắc độc lập có điều kiện khác nhau. Với fork C→X,C→Y, X và Y độc lập khi biết C. Với collider X→C←Y, điều kiện hóa trên C có thể tạo phụ thuộc giữa X,Y. Không đọc mọi mũi tên của một mạng học từ quan sát thành tác động nhân quả.

Suy luận chính xác có thể liệt kê mọi cấu hình biến ẩn, hoặc variable elimination tái sử dụng factor. Độ phức tạp tăng theo treewidth, không chỉ số nút. Học tham số khi biết graph khác học cấu trúc; graph nhiều cha đòi bảng CPT lớn và nhiều dữ liệu. LAB-BAYES có DAG ba biến và kiểm tra tổng joint=1 cùng xác suất hậu nghiệm khớp BernoulliNB. Đây không phải thuật toán tự tìm DAG tốt nhất.

## Rule-based và associative classification

Luật IF điều kiện THEN lớp có coverage và độ chính xác phân loại/confidence. Luật có thể xung đột, nên cần thứ tự ưu tiên, bỏ phiếu hoặc trọng số; không luật nào khớp thì có default. Sequential covering học một luật tốt, loại/giảm trọng số các dòng đã cover rồi lặp; cần pruning để tránh thuộc lòng. Trích rule từ cây cho cấu trúc khác với học trực tiếp rule.

Associative classification sinh mẫu có label ở vế phải rồi chọn/prune rules; CBA, CMAR, CPAR có cơ chế khác nhau về sinh, chọn và phối hợp luật. Bản giáo dục LAB-RULE sinh điều kiện 1-2 item, giữ confidence≥0.8 và coverage≥2, dự đoán bằng luật đầu khớp. Nó minh họa nguyên lý chứ không thay cài đặt đầy đủ các phương pháp lịch sử. Với dữ liệu thật, discretization và chọn rule phải nằm trong tập huấn luyện.

## Bài tập và lời giải

Bài tính: nút có p=(0.75,0.25), Gini=1-0.5625-0.0625=0.375; entropy khoảng 0.8113 bit. Bài lỗi: chia theo Customer ID cho tập huấn luyện thuần không chứng minh dự báo người mới tốt. Bài khái niệm: vì sao BernoulliNB xét cả bit 0 còn MultinomialNB không dùng cùng công thức? Vì hai generative models khác nhau. Vận dụng: đổi alpha NB trong CV tập huấn luyện; ghi tác động lên độ bao phủ/độ chuẩn xác thay vì chỉ một độ chính xác phân loại.

# Phân loại nâng cao và ensemble

## k-nearest neighbors

kNN lưu tập huấn luyện và dự đoán theo k láng giềng gần nhất, thường đa số hoặc trọng số nghịch khoảng cách. k nhỏ ít bias nhưng phương sai cao; k lớn làm mượt và có thể bỏ nhóm hiếm. Thang đo của đặc trưng, cách đo khoảng cách, quy tắc xử lý hòa, dữ liệu thiếu và số chiều đều ảnh hưởng đến kết quả. Fit nhẹ không có nghĩa toàn bộ phương pháp rẻ: brute-force prediction cho m query là O(mnd), chưa kể chọn láng giềng; tree index có thể hiệu quả ở chiều thấp nhưng suy giảm ở chiều cao.

Ví dụ query x=3 trên tập huấn luyện một chiều: (1,A),(2,A),(4,B),(9,B). k=1 gặp tie giữa 2 và 4 nên quy tắc tie phải rõ; k=3 chọn 2,4,1 nên đa số A. Nếu đặc trưng thứ hai là thu nhập hàng trăm nghìn chưa được chuẩn hóa thang đo, thứ tự gần có thể đổi hoàn toàn. Không coi k lẻ là đủ loại mọi tie khi có nhiều hơn hai lớp hoặc khoảng cách bằng nhau.

## Logistic regression và SGD

Binary logistic dùng $p=\sigma(w^Tx+b)$ và binary cross-entropy. Với một mẫu, gradient theo logit là p-y; trung bình qua n mẫu rồi thêm điều chuẩn. Softmax mở rộng sang nhiều lớp và cross-entropy categorical. Tên regression phản ánh mô hình log-odds, đầu ra nghiệp vụ vẫn là phân loại. Hệ số log-odds phụ thuộc thang đo, biến kiểm soát và điều chuẩn; không tự là odds ratio nhân quả.

SGD cập nhật theo một mẫu hoặc minibatch thay cho full gradient; tốc độ học, thứ tự mẫu, stopping và averaging ảnh hưởng nghiệm. `SGDClassifier(loss='log_loss')` học mô hình tuyến tính với loss logistic nhưng không bảo đảm cùng kết quả `LogisticRegression` dùng solver khác và quy ước điều chuẩn khác. Trong stream, `partial_fit` yêu cầu cung cấp classes phù hợp; scaler cũng phải cập nhật theo luồng mà không nhìn tương lai.

## Support vector machines

Soft-margin SVM tối ưu $\frac12\|w\|^2+C\sum_i\max(0,1-y_i(w^Tx_i+b))$ với y∈{-1,1}. Margin hình học là khoảng cách tới hyperplane, không là xác suất. C lớn phạt vi phạm mạnh, có thể tăng khớp tập huấn luyện; C nhỏ điều chuẩn mạnh hơn. Kernel $K(x,z)$ tính tích vô hướng trong không gian đặc trưng mà không dựng mapping tường minh, với điều kiện kernel phù hợp.

RBF kernel $\exp(-\gamma\|x-z\|^2)$, gamma lớn ảnh hưởng từng điểm hẹp, dễ tạo biên gấp; gamma nhỏ mượt. Thang đo thay đổi khoảng cách nên làm thay ý nghĩa gamma. Kernel SVM có thể cần bộ nhớ cỡ n²; không nói độ phức tạp chung O(nd) như linear SGD. `SVC(probability=True)` cần hiệu chuẩn bổ sung và chi phí; decision_function không tự có ngưỡng xác suất 0.5.

LAB-CLASS so RBF-SVM với logistic/kNN trên wine, giữ nguyên phép chia dữ liệu và thực hiện chuẩn hóa bên trong từng phần huấn luyện của CV. Kết quả CV cao trên 178 mẫu wine không chứng minh ưu thế trên spam hoặc giá nhà. Hyperparameter selection phải đánh giá cả pipeline; nếu thử nhiều grid, nested CV giúp ước lượng quy trình lựa chọn thay vì báo điểm tốt nhất trong cùng CV như không thiên lệch.

## Mạng nơ-ron và lan truyền ngược

Một hidden layer: $Z_1=XW_1+b_1$, $H=\tanh Z_1$, $Z_2=HW_2+b_2$, $P=\sigma Z_2$. Với BCE trung bình, $\Delta_2=(P-Y)/n$. Sau đó $\nabla W_2=H^T\Delta_2$, $\nabla b_2=\sum_i\Delta_{2i}$; $\Delta_1=(\Delta_2W_2^T)\odot(1-H^2)$, $\nabla W_1=X^T\Delta_1$. Đây là chain rule đi ngược đồ thị tính toán, không là một cách tùy ý “truyền lỗi”.

LAB-MLP dùng mạng 2-3-1 học XOR. Mô hình tuyến tính không tách XOR trong không gian gốc; hidden phi tuyến cho biểu diễn mới. Có 6 trọng số W1, 3 bias hidden, 3 trọng số W2 và 1 bias output, tổng 13 tham số. Sai phân kiểm tra từng tham số trước tập huấn luyện; lưu loss theo iteration. 100% trên bốn điểm tập huấn luyện chỉ chứng minh ví dụ cơ chế học được, không đo tổng quát hóa.

ReLU giảm một số vấn đề saturation nhưng có dead units; sigmoid/tanh bão hòa cho gradient nhỏ; khởi tạo và chuẩn hóa giúp tối ưu. Batch size, learning rate, depth, width và điều chuẩn tương tác. Early stopping cần tập thẩm định riêng, không dùng tập kiểm tra. MLP của scikit-learn trong LAB-CLASS dùng solver lbfgs trên mẫu nhỏ, khác loop gradient descent tự cài; hai ví dụ bổ sung chứ không giả cùng optimizer.

## Bagging, random forest và boosting

Bagging fit các learner trên bootstrap samples rồi average/vote, giảm phương sai khi learner có biến động và tương quan không quá cao. Random forest thêm lựa chọn đặc trưng ngẫu nhiên ở split để giảm tương quan cây. Out-of-bag dùng các dòng không nằm trong bootstrap của từng cây để ước lượng nội bộ; cần xét structure group/time trước khi dùng như đánh giá triển khai. RF không tự khắc phục rò rỉ thông tin.

AdaBoost tăng trọng số các quan sát khó theo lỗi learner; phiên bản nhị phân cổ điển dùng $\alpha_t=\frac12\log[(1-\epsilon_t)/\epsilon_t]$ và $w_i\leftarrow w_i\exp(-\alpha_ty_ih_t(x_i))$. Công thức này không phải nguyên xi mọi implementation multiclass hiện đại. Gradient boosting học learner mới để xấp xỉ âm gradient loss hiện tại; với squared error, đó là phần dư. Learning rate nhỏ thường cần nhiều cây, nhưng không có bảo đảm cứ nhỏ là tốt hơn.

Voting tổng hợp dự đoán của các mô hình định trước; stacking học meta-learner trên out-of-fold predictions. Nếu meta-learner dùng prediction trên chính tập huấn luyện của base learner đã fit, nó thấy tín hiệu quá lạc quan. Imbalance có thể xử lý class_weight, ngưỡng, undersampling/oversampling; mọi resampling phải nằm trong tập huấn luyện của từng phần chia. SMOTE trên không gian one-hot cần thận trọng vì có thể tạo tổ hợp không có ý nghĩa.

## Semi-supervised, active và transfer learning

Self-training gán nhãn giả cho điểm chưa nhãn có confidence cao rồi học lại; lỗi tự tin có thể tự củng cố. Label propagation dựa vào graph similarity và giả định nhãn mượt trên graph. Active learning chọn mẫu cần người gán nhãn, ví dụ uncertainty hoặc diversity, nhưng cần đánh giá trên holdout không bị selection của vòng active. Transfer learning tái sử dụng biểu diễn/tham số giữa miền, phải kiểm tra khác phân phối và nhãn.

Các nội dung này là mở rộng của phương pháp nâng cao [@han, ch. 9], không có nhãn/source domain phù hợp trong bản dữ liệu cố định để chứng minh ứng dụng kinh doanh. Ví dụ nhỏ bổ sung trong notebook chỉ kiểm tra cơ chế. Không gọi một thay đổi tập huấn luyện/tập kiểm tra ngẫu nhiên trên cùng wine là đã kiểm chứng chuyển miền hoặc active learning tiết kiệm chi phí thật.

## Bài tập và lời giải

Tính hinge loss với y=1, điểm đánh giá=0.2: max(0,0.8)=0.8; với điểm đánh giá=2 là 0. Bài lỗi: chuẩn hóa tập kiểm tra riêng bằng mean tập kiểm tra khiến đơn vị đặc trưng lệch tập huấn luyện. Bài backprop: shape H=(n,3), delta2=(n,1), H.T@delta2=(3,1), khớp W2. Vận dụng: so depth forest và số cây trong tập thẩm định; tăng số cây thường giảm nhiễu Monte Carlo nhưng không sửa bias của đặc trưng hoặc nhãn.
