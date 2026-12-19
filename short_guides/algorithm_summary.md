# Cách đọc tổng kết và chọn họ phương pháp

Tài liệu này hệ thống hóa các phương pháp trong đề cương, slide và phần mở rộng của giáo trình. Mỗi mục làm rõ bài toán, cơ chế, ý nghĩa tham số, ứng dụng và điều kiện cần kiểm tra. Đây là bản giải thích để chọn và đọc thuật toán; bản tra cứu thi cùng thư mục ưu tiên công thức và phép tính nhanh, còn tài liệu 109 trang có bài tập, lời giải và code đầy đủ.

**Ký hiệu:** n quan sát, d đặc trưng, C lớp, k cụm hoặc láng giềng theo mục; X có n hàng, d cột. Độ phức tạp nêu cho cách tính cụ thể hoặc một vòng chính, không khẳng định mọi implementation có cùng chi phí. Phiên bản giáo dục trong notebook không được coi là đã thực hiện mọi tối ưu của thuật toán lịch sử.

|Câu hỏi đặt ra|Họ phương pháp|Đầu ra có nghĩa gì|
|---|---|---|
|Trong dữ liệu có gì?|Thống kê, trực quan, AOI, OLAP|Tóm tắt theo đơn vị và mẫu số đã chọn|
|Các mục nào hay cùng xuất hiện?|Apriori, FP-growth, Eclat|Tập/luật có tần suất, không tự có thứ tự hoặc nhân quả|
|Đối tượng mới thuộc lớp nào?|Cây, Bayes, logistic, kNN, SVM, MLP, ensemble|Nhãn/score theo nhãn đã định nghĩa|
|Một đại lượng sẽ có giá trị bao nhiêu?|Least squares, Ridge, Lasso, phi tuyến, forest|Dự đoán số trong phạm vi đánh giá|
|Những đối tượng nào tương tự?|Phân hoạch, phân cấp, mật độ, lưới, mô hình|Nhóm theo biểu diễn và tiêu chí đã chọn|
|Điểm nào khác thường?|Thống kê, kNN/LOF, Isolation Forest, One-Class SVM|Cảnh báo cần diễn giải, không tự xác nhận lỗi/gian lận|
|Thứ tự, liên kết, vị trí có quan trọng?|Chuỗi, graph, không gian, text|Mẫu phụ thuộc representation và thời điểm|

Không chọn phương pháp chỉ vì có tên trong thư viện. Bắt đầu từ một dòng biểu diễn gì, mục tiêu nào có nhãn, thông tin nào biết ở thời điểm dự báo và sai lầm nào cần tránh. Dữ liệu nhỏ, sạch, có nhãn không giống stream lớn chưa nhãn. Trước mô hình phức tạp cần baseline: lớp phổ biến, trung bình/trung vị, seasonal naive hoặc một quy tắc nghiệp vụ đơn giản.


**Thuật ngữ dùng chung:** feature = đặc trưng; learner/estimator = mô hình hoặc bộ học; score = điểm đánh giá; metric = độ đo; train/validation/test = tập huấn luyện/thẩm định/kiểm tra; fit = học tham số; tuning = lựa chọn siêu tham số; loss = hàm mất mát; baseline = mô hình đối chứng; leakage = rò rỉ thông tin; noise = nhiễu. Tên thuật toán, tham số và API giữ nguyên để đối chiếu notebook.

**Ba lớp kiến thức:** thuật toán cốt lõi được giải thích và có thực hành; biến thể nâng cao được so nguyên lý; một số phương pháp lịch sử như Star-Cubing, STING, CLIQUE, CHAMELEON, CBA/CMAR/CPAR được trình bày cơ chế nhưng notebook không nhận là triển khai đầy đủ mọi bước/tối ưu. Dữ liệu ví dụ giả định được phân biệt với snapshot public và benchmark.

# Quy trình học, chuẩn bị và biểu diễn

## KDD và CRISP-DM: quy trình quyết định trước thuật toán

**Ý nghĩa.** KDD đi từ làm sạch, tích hợp, lựa chọn, biến đổi tới khai phá, đánh giá và trình bày tri thức. CRISP-DM đặt thêm việc hiểu kinh doanh và triển khai trong vòng đời dự án. Chúng là quy trình lặp, không phải các estimator để gọi fit.

**Cách áp dụng.** Viết câu hỏi thành quần thể, đơn vị, thời điểm, horizon, nhãn, đầu ra và tiêu chí. Kiểm toán dữ liệu trước chọn mô hình. Sau khi có kết quả, kiểm tra nó có trả lời đúng câu hỏi và có thể hành động không; có thể phải quay lại định nghĩa nhãn. Với spam, một tin mới là đối tượng; với phân khúc, một khách trong cửa sổ thời gian là đối tượng; không lấy một dòng hàng thay khách mà không tổng hợp.

**Ứng dụng.** Thiết kế đề tài bán lẻ, tín dụng, rời bỏ khách, nhu cầu hoặc chất lượng vận hành. **Giới hạn.** Tính đủ bước không chứng minh nhãn đúng hay kết quả có nhân quả. Một model có điểm cao nhờ dùng thông tin sau sự kiện vẫn không phù hợp nhiệm vụ. Trong notebook: LAB-KDD và các case LAB-SPAM, LAB-REG thể hiện quy trình.

## Điền thiếu và phát hiện sai lệch dữ liệu

**Cơ chế.** Mean/median/mode imputation dùng thống kê học từ train để thay ô thiếu; KNN dùng láng giềng; iterative imputation dùng các biến còn lại dự đoán luân phiên. Missing indicator ghi việc thiếu như một đặc trưng. Xóa dòng/biến là lựa chọn về quần thể và thông tin, không phải giải pháp mặc định theo ngưỡng 5% hoặc 50%.

**Ý nghĩa.** Mean giữ trung bình phần quan sát nhưng thường làm giảm phương sai sau điền; median bền với cực trị hơn nhưng không khôi phục bất định. MAR/MCAR/MNAR nói cơ chế thiếu có thể gây thiên lệch khác nhau. Nếu người có thu nhập cao dễ bỏ câu trả lời, xóa dù ít dòng vẫn có thể làm lệch đuôi trên.

**Ứng dụng.** Bảng khách, thuê nhà, khảo sát nhiều loại biến. Học imputer trong Pipeline từng train fold, áp lên validation/test. Không điền nhãn test hoặc học mean toàn bảng trước chia. Muốn suy luận bất định có thể cần multiple imputation chứ không một bảng điền đơn. LAB-PREP minh họa các nhóm cột và phạm vi fit.

## Scaling, encoding và discretization

**Scaling.** StandardScaler học mean/SD train, RobustScaler dùng median/IQR, MinMax dùng min/max. Scale giúp các feature đóng góp theo đơn vị đã chọn trong kNN, SVM, k-means và tối ưu gradient; không cần như một yêu cầu phổ quát cho cây chia một chiều. Cột hằng cần quy tắc ổn định; test có thể vượt khoảng MinMax train.

**Encoding.** One-hot cho nominal tạo cột nhị phân; ordinal encoding áp thứ tự được chấp nhận. Dùng số 0,1,2 cho vùng không tự có ý nghĩa khoảng cách. Target encoding dựa nhãn cần cross-fit để tránh dòng được mã hóa từ chính y của nó. Unknown levels cần xử lý khi dự đoán.

**Discretization.** Equal-width chia miền theo độ rộng; equal-frequency chia theo phân vị; kmeans bins theo tâm; supervised bins dựa y. Chúng giảm chi tiết để sinh luật hoặc phân tích, có thể mất tín hiệu. Fit biên trên train nếu phục vụ dự đoán. Ví dụ tuổi được nhóm để học luật dễ đọc, nhưng biên tuổi phải có lý do và không được chỉnh liên tục theo test. LAB-PREP in bin_edges để thấy thực tế, không chỉ mã bin.

## Feature selection: giữ biến và kiểm soát tìm kiếm

**Filter** dùng statistic riêng như variance, chi-square, mutual information; **wrapper** thử các tập con theo score model; **embedded** học chọn biến trong mục tiêu như Lasso. Đầu ra là tập cột, không tạo cùng loại biểu diễn mới như PCA. Correlation cao có thể gợi dư thừa tuyến tính, không xác nhận hai cột cùng nghĩa.

**Cách dùng.** Đặt selector vào Pipeline cùng preprocessing/model, chọn số biến bằng validation/CV. Chi-square feature selector của sklearn yêu cầu giá trị không âm; không đưa z-score âm rồi tắt lỗi. Search tập con có thể rất tốn vì không gian 2^d; greedy forward/backward giảm tìm kiếm nhưng không bảo đảm subset toàn cục tốt nhất.

**Ứng dụng.** Giảm chi phí đo, tăng khả năng đọc, giảm nhiễu trong dữ liệu nhiều biến. **Giới hạn.** Tối ưu selector trên toàn y trước CV là leakage. Biến không được chọn không có nghĩa không có tác động thực; các feature tương quan có thể thay thế nhau. Độ ổn định qua lấy mẫu và mục tiêu nghiệp vụ cần được xem cùng score.

## PCA và SVD: tạo không gian ít chiều

**Bài toán.** PCA tìm các hướng trực giao giữ phương sai nhiều nhất và xấp xỉ hạng thấp tốt theo sai số bình phương của dữ liệu đã định tâm. Tính tâm → chọn scale → covariance → eigenvectors giảm dần → chiếu $Z=X_cV_k$. Tái tạo $\hat X_c=ZV_k^T$ rồi thêm tâm.

$$S=X_c^TX_c/(n-1),\quad Sv_j=\lambda_jv_j,\quad
\text{tỷ lệ giữ}=\frac{\sum_{j\le k}\lambda_j}{\sum_j\lambda_j}.$$
SVD $X_c=U\Sigma V^T$ cho cùng không gian chính, với lambda=sigma²/(n-1). Full covariance/eigendecomposition có thể tốn theo d²/d³; lựa chọn solver/SVD/truncated thay chi phí, không có một Big-O cho mọi trường hợp.

**Ứng dụng.** Trực quan wine, dữ liệu cảm biến, giảm tương quan, tái tạo ảnh. Tham số n_components điều khiển mức nén; scale đổi ý nghĩa variance. **Giới hạn.** Variance lớn không nhất thiết quan trọng cho nhãn; PCA tuyến tính không tìm mọi manifold. Dấu vector riêng tùy ý; eigenvalues bằng nhau cho phép quay cơ sở. Sparse TruncatedSVD thường không center và không chính là PCA centered. LAB-PCA đối chiếu eigen/SVD/sklearn; LAB-GRAPH minh họa digits.

## Kho dữ liệu, OLAP và attribute-oriented induction

**Cơ chế kho.** Chọn grain fact → xác định dimension/khóa phiên bản → ETL/ELT → kiểm tra row count, khóa và measures → tổ chức tổng hợp. Star, snowflake, constellation khác cấu trúc dimension/fact. ROLAP dùng quan hệ, MOLAP đa chiều, HOLAP kết hợp; materialization đánh đổi lưu/cập nhật với truy vấn.

**OLAP** slice/dice chọn vùng, roll-up/drill-down đổi mức, pivot đổi trục. Measures additive cộng được theo các chiều phù hợp; tồn kho là semi-additive theo thời gian; distinct customer và tỷ lệ cần tính lại. AVG phải giữ SUM và COUNT. d chiều có 2^d cuboids nhưng số ô còn phụ thuộc cardinality/sparsity.

**AOI.** Dựa concept hierarchy như city → region, các giá trị chi tiết được nâng cấp, thuộc tính không phù hợp có thể bỏ, tuple trùng sau tổng quát được gộp với trọng số. Characterization mô tả một lớp; discrimination so các lớp cùng mức và đúng mẫu số. Dùng tổng kết hồ sơ khách/hành vi cửa hàng. Tổng quát quá mạnh che nhóm nhỏ; không đảo xác suất “vùng trong lớp” thành “lớp trong vùng”. LAB-OLAP/LAB-AOI có kiểm tra tổng và tỷ trọng.

## BUC, MultiWay, Star-Cubing và cube nâng cao

**BUC** phân hoạch theo giá trị từng chiều, kiểm tra ngưỡng count rồi đệ quy; cần cả lựa chọn ALL để bao mọi cuboid. COUNT không âm cho phép prune nhánh count thấp vì các ô chi tiết không lớn hơn cha. SUM có âm không có cùng bảo đảm. Ví dụ(N, A),(N, A),(S, B), ngưỡng 2 giữ apex 3, N2, A2,(N, A)2.

**MultiWay** chia mảng thành chunk và chia sẻ các phép tổng hợp nhiều chiều. **Star-Cubing** kết hợp cấu trúc cây, chung tiền tố/star reduction và cách duyệt để giảm trùng tính. Cả hai là chiến lược thực thi có điều kiện dữ liệu/bộ nhớ, không chỉ đặt tên khác cho một groupby.

**Ứng dụng.** Phân tích bán hàng nhiều chiều và iceberg chỉ giữ các ô đủ lượng. Shell fragments lưu các nhóm chiều nhỏ; sampling cube ước lượng có bất định; discovery-driven dùng residual để gợi nơi drill; ranking cube hỗ trợ top-k. Không nhận ô bất thường trong cube là sai phạm. LAB-ADVANCED có BUC-style count nhỏ, không triển khai mọi tối ưu Star-Cubing.

# Khai phá tập mục và quy tắc

## Apriori: tận dụng tính phản đơn điệu

**Nguyên lý.** Nếu Y chứa X thì mọi giỏ chứa Y cũng chứa X, nên count(Y)≤count(X). Tập không phổ biến không thể có superset phổ biến. Đếm singleton → L1; join L(k-1)→candidate Ck; loại candidate có tập con k-1 không thuộc L(k-1); scan đếm; giữ Lk; lặp đến rỗng.

**Tham số.** Min_support là tỷ lệ, count tối thiểu là ceil(n*min_support). Giảm ngưỡng giữ nhiều mẫu hiếm nhưng tăng số pattern/chi phí và rủi ro tình cờ. Confidence dùng sau để lọc luật, cần support của vế trái; không thay minsup bằng confidence.

**Ứng dụng.** Giỏ hàng, nhóm triệu chứng hoặc sự kiện đồng xuất hiện đã có định nghĩa giao dịch. Với ABC, AB, AC, BC, ABC, minsup 0.4: singles 4, cặp 3, ABC2. A → B có support 0.6, confidence 0.75, lift 0.9375. **Giới hạn.** Nhiều scan/candidate; output có thể mũ. Giỏ là tập: item lặp trong một giỏ không tăng support nhị phân. Luật không có thứ tự thời gian và không xác nhận tác động bán chéo. LAB-APR/LAB-BASKET kiểm chứng số đếm.

## FP-growth: nén các tiền tố chung

**Cơ chế.** Quét count, loại item không đủ support; sắp mỗi giỏ theo thứ tự toàn cục; chèn vào FP-tree và cập nhật count/header; khai phá item hậu tố theo support tăng dần; lấy các đường tổ tiên với trọng số bằng count node item; dựng conditional tree rồi đệ quy. Tránh sinh candidate theo tầng như Apriori.

**Ví dụ.** Ở bộ 5 giỏ trên, conditional base của C là AB:2, A:1, B:1. Trong base, count A3, B3, AB2 nên suy AC3, BC3, ABC2. Không dùng count node tổ tiên thay trọng số đường, nếu không support bị phóng đại. Header dùng liên kết hoặc danh sách node cùng item, không gộp nhầm mọi node cùng tên thành một node.

**Ứng dụng.** Khai phá nhiều tập thường xuyên khi nén prefix có ích. **Giới hạn.** Cây có thể lớn khi ít chia sẻ tiền tố; số output vẫn mũ trong tình huống xấu. Không thể hứa luôn nhanh hơn Apriori từ một snapshot 298 giỏ. LAB-FP có bản giáo dục đệ quy; LAB-BASKET đối chiếu toàn bộ itemset → support với mlxtend rồi đếm lại rule trực tiếp.

## Eclat, closed/maximal và constraints

**Eclat** đổi biểu diễn từ danh sách giỏ sang TID set mỗi item; count tập kết hợp bằng cỡ giao TID sets. DFS tăng trưởng từ các giao thích hợp, dùng được bitset/diffset để giảm chi phí tùy density. Ví dụ T(A)={1,2,3,5}, T(B)={1,2,4,5}→T(AB)={1,2,5}. Hợp số item mới phải giao TID, không hợp TID.

**Closed** không có proper superset cùng support; **maximal** không có proper superset phổ biến. Closed cho nén vẫn giữ thông tin support qua closure; maximal mất support tập con. Không dùng bảng chỉ maximal để tính đủ mọi luật như có support đầy đủ. Cả hai là dạng mẫu kết quả, không đồng nghĩa một thuật toán duy nhất.

**Constraints/mẫu nâng cao.** Multilevel dùng hierarchy; multidimensional trộn thuộc tính; monotone/anti-monotone/succinct/convertible cho các cách lọc hợp lệ khác nhau. Pattern dài, colossal hoặc approximate/compressed cần công bố đánh đổi độ đầy đủ. **Ứng dụng.** Giảm mẫu dư thừa và tập trung mẫu có ý nghĩa nghiệp vụ. **Giới hạn.** Ràng buộc mean giá không anti-monotone tổng quát; đẩy một điều kiện lọc sai vào đầu có thể làm mất đáp án. LAB-ADVANCED kiểm tra Eclat khớp count Apriori.

## Luật kết hợp và associative classification

**Đọc luật mô tả.** Support=s(AB), confidence=s(AB)/s(A), lift=s(AB)/[s(A)s(B)]. Leverage đo chênh so độc lập; conviction xét mức vi phạm hướng A → B dưới điều kiện mẫu số. Confidence cao có thể chỉ do B rất phổ biến. Chọn luật cần count, độ ổn định, redundancy và khả năng hành động, không chỉ điểm lift lớn của vài giao dịch.

**Dùng để phân loại.** Associative classification đặt nhãn ở vế phải, học điều kiện từ train rồi chọn và phối hợp luật. CBA có cơ chế sắp/chọn classifier; CMAR dùng nhiều luật theo thiết kế riêng; CPAR có chiến lược tìm và gán trọng số khác. Một toy classifier chọn rule đầu khớp chỉ minh họa nguyên lý, chưa là cả ba phương pháp.

**Ứng dụng.** Quy tắc mô tả nhóm rủi ro dễ đọc hoặc gợi tập điều kiện chung. **Kiểm tra.** Coverage đủ lớn, conflict resolution, default class, rời rạc hóa trong train và đánh giá nhóm chưa thấy. Rule dễ diễn giải vẫn có thể dùng thông tin tương lai hoặc overfit. LAB-RULE dùng điều kiện 1-2 item để thấy cách xung đột được xử lý.

# Học có giám sát: phân loại và hồi quy

## Cây quyết định: chia không gian thành các vùng dễ đọc

**Nguyên lý.** Tại mỗi nút, chọn feature/ngưỡng làm các nhóm con thuần hơn. Impurity là entropy hoặc Gini; gain bằng impurity cha trừ tổng impurity con có trọng số. Tạo các nút con và lặp đến điều kiện dừng, gán lớp/phân phối ở lá. Hệ rule là các đường root-to-leaf.

**Biến thể.** ID3 gắn information gain; C4.5 mở rộng gain ratio và xử lý biến/liên tục/missing theo thiết kế; CART chia nhị phân và cắt tỉa cost-complexity. Thay criterion='entropy' trong sklearn không tạo đủ C4.5. Các cài đặt khác nhau về missing, categorical, split search nên không gán một chi phí duy nhất cho mọi cây.

**Tham số/ứng dụng.** Max_depth, min_samples_leaf, pruning alpha cân bằng độ phức tạp; chọn trên validation. Hợp phân loại khách/chấm điều kiện và giải thích đường quyết định. Mô hình không đòi scale cho split một chiều đơn điệu. **Giới hạn.** Dễ biến động khi dữ liệu thay đổi; ID nhiều mức có thể ghi nhớ; leaf probability ít mẫu không ổn định; importance theo impurity có bias cardinality. LAB-TREE in rule và tuning train CV.

## Naive Bayes: phân loại từ mô hình xác suất đơn giản

**Nguyên lý.** Bayes kết hợp prior với likelihood. Naive Bayes phân rã likelihood thành tích theo feature khi đã biết lớp; so log posterior chưa chuẩn hóa để tránh underflow. Không giả độc lập mọi cột trong toàn quần thể.

**Chọn biến thể.** Gaussian cho biến liên tục với Gaussian trong từng lớp; Bernoulli cho hiện diện/vắng mặt; multinomial cho count/đặc trưng không âm hay dùng text; categorical cho các mức rời rạc. Alpha smoothing xử lý zero count, không khắc phục mọi phụ thuộc. Công thức Bernoulli mẫu số N_c+2 alpha khác multinomial tổng token+alpha*V.

**Ứng dụng.** Spam, text classification, baseline nhanh, những bài cần chi phí fit thấp. Với dữ liệu dense đơn giản fit khoảng O(nd), prediction mỗi điểm khoảng O(Cd), sparse thay phụ thuộc vào nonzero entries. **Giới hạn.** Probability dễ kém calibrated khi giả định sai; không dùng GaussianNB cho sparse text chỉ vì cùng tên Bayes. LAB-BAYES đối chiếu posterior Bernoulli tự tính với thư viện; LAB-SPAM so MultinomialNB trong pipeline.

## Bayesian networks: mô tả phụ thuộc bằng DAG

**Cơ chế.** Graph có hướng không chu trình và CPT cho mỗi biến theo cha tạo joint $\prod_jP(X_j|Pa_j)$. Khi có evidence, nhân factors, cộng biến ẩn rồi chuẩn hóa để lấy posterior. Variable elimination giảm tính lại, chi phí phụ thuộc treewidth/cardinality.

**Giải nghĩa.** Cấu trúc biểu diễn độc lập có điều kiện theo graph. Fork C → X, C → Y cho X⊥Y|C; collider X → C←Y có thể tạo phụ thuộc khi biết C. Học tham số của graph cho trước khác khám phá graph tốt từ dữ liệu. Không mọi mũi tên học từ quan sát đều là causal.

**Ứng dụng.** Hệ chẩn đoán, phân tích rủi ro, đánh giá bằng chứng khi cần nhìn rõ quan hệ giả định. **Giới hạn.** Nhiều cha tạo CPT lớn, thiếu dữ liệu khó ước lượng, inference có thể đắt. LAB-BAYES có DAG3 biến và kiểm tra joint tổng 1 cùng posterior; chưa là một bộ học cấu trúc tổng quát.

## Học luật trực tiếp và sequential covering

**Cơ chế.** Tìm một điều kiện có chất lượng và coverage đủ; thêm vào tập rule; loại hoặc giảm trọng số các điểm đã được giải thích theo thiết kế; lặp đến khi không còn cải thiện; prune để giảm overfit. Khi prediction, phải có rule ordering, vote hoặc cách giải quyết conflict và default class.

**Ý nghĩa.** Coverage trả lời rule áp cho bao nhiêu dữ liệu; rule accuracy/confidence trả lời trong phần áp đó có bao nhiêu nhãn đúng. Một rule đúng 100% trên một dòng có thể không đáng tin bằng rule hơi thấp hơn nhưng có số mẫu lớn. Pruning và validation cần thiết tương tự cây.

**Ứng dụng.** Phân loại có giải thích bằng điều kiện, các hệ hỗ trợ quyết định hoặc báo cáo nghiệp vụ. **Giới hạn.** Search tổ hợp điều kiện tốn kém, các rule có thể xung đột hoặc không cover điểm mới; tối ưu thứ tự có thể phụ thuộc heuristic. Trích rule từ một cây khác cơ chế tìm rule trực tiếp. Kiểm tra label leakage và proxy vẫn bắt buộc dù ngôn ngữ IF-THEN dễ đọc.

## k-nearest neighbors: dự đoán từ các ví dụ gần

**Bước làm.** Chọn representation/metric → chuẩn hóa bằng train khi phù hợp → tính khoảng cách điểm truy vấn tới train → chọn k láng giềng → vote cho classification hoặc trung bình có/không trọng số cho regression. kNN là lazy learning vì phần lớn tính toán chờ tới điểm truy vấn.

**Tham số.** k nhỏ nhạy noise, ít làm mượt; k lớn dễ bỏ cấu trúc nhỏ. Weight='distance' tăng ảnh hưởng điểm gần, phải xử lý distance 0. Metric phải hợp loại biến: Euclidean cho số scale phù hợp, Jaccard cho tập, cosine cho hướng text. k lẻ không loại hết tie nhiều lớp.

**Ứng dụng.** Gợi trường hợp tương tự, phân loại nhỏ, baseline phi tuyến. Brute-force m điểm truy vấn khoảng O(mnd); tree index có thể giảm trong chiều thấp nhưng không luôn trong chiều cao. **Giới hạn.** Nhiều feature noise, scale lệch, imbalance và số train lớn làm yếu hoặc chậm; “không có training nặng” không nghĩa không tốn tài nguyên. LAB-CLASS so trên cùng wine split.

## Logistic regression và SGD: biên tuyến tính có xác suất

**Logistic.** Nhị phân dùng p=sigmoid(wᵀx+b), tối thiểu BCE cộng penalty. Hệ số tuyến tính trong log-odds; softmax mở rộng nhiều lớp. C trong sklearn điều khiển nghịch cường độ regularization theo quy ước solver. Scale giúp so mức penalty giữa feature.

**SGD.** Thay full gradient bằng gradient một mẫu/minibatch. Học nhanh hoặc tăng dần, nhưng learning rate, schedule, shuffle, stopping và scale ảnh hưởng hội tụ. `SGDClassifier(loss='log_loss')` cùng họ loss không bảo đảm cùng hệ số với LogisticRegression vì optimizer và quy ước penalty khác.

**Ứng dụng.** Baseline phân loại khách/spam sparse, cần prediction nhanh và hệ số dễ kiểm tra. **Giới hạn.** Biên tuyến tính trong feature hiện có bỏ cấu trúc phi tuyến nếu chưa thêm feature; probability phải đánh giá calibration; coefficient không mặc định causal. Với partial_fit, cần biết classes và cập nhật preprocessing theo dữ liệu sẵn có, không nhìn tương lai. LAB-CLASS/LAB-SPAM có pipeline.

## SVM: tối đa hóa biên và kernel

**Mục tiêu.** Soft-margin cân bằng chuẩn w và hinge loss khi y∈{-1,1}: $\frac12\|w\|^2+C\sum_i\max(0,1-y_i(w^Tx_i+b))$. Những điểm hỗ trợ quyết định biên. Margin là khoảng cách hình học, khác xác suất đúng của prediction.

**Kernel/siêu tham số.** Kernel hợp lệ tính tích vô hướng trong không gian feature. RBF=exp(-gamma*distance²); gamma lớn cho ảnh hưởng rất cục bộ, C lớn phạt vi phạm mạnh. C và gamma phải tuning cùng scale bên trong train. Mọi similarity không tự là PSD kernel; biến đổi dữ liệu làm đổi ý nghĩa khoảng cách.

**Ứng dụng.** Phân loại phi tuyến với dữ liệu cỡ vừa; SVM tuyến tính thường phù hợp văn bản nhiều chiều. **Giới hạn.** Kernel có thể tốn bộ nhớ cỡ n² và training lớn; không dùng complexity linear của SGD cho mọi SVC. Decision_function cho score, probability=True có học hiệu chuẩn/chi phí riêng. LAB-CLASS minh họa RBF trên wine, không suy ưu thế trên mọi miền từ một điểm đánh giá trên bộ dữ liệu đối chiếu.

## MLP và backpropagation: học biểu diễn phi tuyến

**Cơ chế.** Lan truyền xuôi tính các tổ hợp tuyến tính và hàm kích hoạt; hàm mất mát so đầu ra với nhãn; lan truyền ngược áp quy tắc đạo hàm hàm hợp từ đầu ra về lớp ẩn. Bộ tối ưu cập nhật trọng số và hệ số chặn, rồi lặp đến điều kiện dừng. Không phải chỉ “truyền lỗi ngược” mà là đạo hàm của chính đồ thị tính toán.

Với $H=\tanh(XW_1+b_1)$, $P=\sigma(HW_2+b_2)$ và BCE trung bình:
$$\Delta_2=(P-Y)/n,\qquad \nabla W_2=H^T\Delta_2,$$
$$\Delta_1=(\Delta_2W_2^T)\odot(1-H^2),\qquad \nabla W_1=X^T\Delta_1.$$
Gradient của mỗi bias là tổng delta tương ứng theo hàng. Chỉ chia n một lần ở đầu ra. Kiểm tra kích thước mảng và đối chiếu sai phân trước khi tin một đường cong mất mát giảm.

**Ứng dụng.** Quan hệ phi tuyến, XOR, biểu diễn phức tạp khi dữ liệu đủ. Độ sâu và số nút, hàm kích hoạt, tốc độ học, kích thước lô, điều chuẩn và dừng sớm có tác động qua lại. **Giới hạn.** Có thể gặp nghiệm cục bộ hoặc điểm yên ngựa, bão hòa kích hoạt, quá khớp và khó giải thích; train chính xác 4 điểm XOR không là holdout test. LAB-MLP dùng NumPy mạng 2-3-1 và gradient-check; MLPClassifier với lbfgs trên wine là optimizer khác.

## Bagging, random forest, voting và stacking

**Bagging** lấy nhiều mẫu bootstrap (lấy mẫu có hoàn lại), huấn luyện các mô hình thành phần rồi bỏ phiếu hoặc lấy trung bình dự đoán. Mục tiêu chính là giảm variance khi learner không tương quan hoàn toàn. **Random forest** thêm bước chọn ngẫu nhiên một tập con đặc trưng ở mỗi phép chia để giảm tương quan giữa các cây. Số cây tăng thường giảm nhiễu tổng hợp, không tự sửa bias của nhãn hoặc feature.

**OOB** dùng các điểm không được lấy trong bootstrap của từng cây cho ước lượng nội bộ. Nếu có dependence group/time, bootstrap theo hàng có thể không phản ánh mục tiêu tương lai/khách mới. Không coi OOB luôn thay được test thiết kế đúng.

**Voting** tổng hợp model đã định; **stacking** học meta-learner từ out-of-fold predictions của base learners. Nếu meta train bằng prediction trên chính dữ liệu base vừa học, nó thấy một bức tranh quá lạc quan. **Ứng dụng.** Bảng kinh doanh phi tuyến, baseline mạnh, giảm phụ thuộc một cây. **Giới hạn.** Tốn tài nguyên, importance cần diễn giải cẩn thận, không miễn nhiễm leakage. LAB-CLASS có bagging/forest; LAB-REG có forest cố định làm đối chứng.

## AdaBoost và gradient boosting

**AdaBoost.** Học tuần tự các learner, điều chỉnh trọng số để chú ý hơn vào các mẫu khó. Công thức binary cổ điển dùng alpha_t=0.5 log((1-error_t)/error_t), cập nhật trọng số theo nhãn và dự đoán; không áp nguyên xi cho mọi implementation multiclass. Learner yếu phải được đánh giá theo phân phối trọng số của lượt đó.

**Gradient boosting.** Thêm learner mới để xấp xỉ âm gradient của loss hiện tại; squared loss cho residual. Learning rate co đóng góp mỗi bước; số cây, depth và subsampling tương tác. Early stopping dựa validation, không test. Histogram-based implementations có tối ưu riêng.

**Ứng dụng.** Bảng cấu trúc, risk scoring, dự báo phi tuyến, khi cần tăng khả năng khớp có kiểm soát. **Giới hạn.** Mẫu sai nhãn/noise có thể bị chú ý quá nhiều; tuning theo test làm mất độc lập. “Boosting mạnh hơn bagging” không là định lý cho mọi dữ liệu. LAB-CLASS so cùng split; đánh giá theo CV và biến thiên, tránh chọn bằng số test đẹp.

## Least squares, Ridge, Lasso, Elastic Net và polynomial

**Least squares** tối thiểu SSE của y-Xw. Dùng QR/SVD/lstsq cho ổn định, không buộc nghịch đảo XᵀX. **Ridge** phạt L2 giúp ổn định hệ số tương quan; **Lasso** phạt L1 tạo một số hệ số 0; **Elastic Net** phối hợp. **Polynomial** tạo các lũy thừa/tương tác, rồi có thể hồi quy tuyến tính theo hệ số.

**Ứng dụng.** Giá nhà, tiền thuê, nhu cầu, số đo liên tục; cần baseline mean/median và metric theo đơn vị. Điều chuẩn alpha chọn trong train CV; scale làm mức phạt giữa biến có ý nghĩa. Hồi quy tuyến tính cho quan hệ theo feature hiện có; “phi tuyến” theo x vẫn có thể tuyến tính theo tham số.

**Giới hạn.** Multicollinearity làm coefficient biến động, dù prediction có thể còn hữu ích; hệ số không tự causal. Polynomial dễ ngoại suy vô lý; log-target cần xét chuyển lại kỳ vọng. R² test có thể âm; MAE và RMSE trả lời mức nhạy lỗi lớn khác. LAB-MATH kiểm tra GD/lstsq, LAB-POLY xem under/overfit, LAB-REG có time holdout và phân tích residual.

## Tuning, cross-validation, calibration và threshold

**CV/search** là thuật toán đánh giá/lựa chọn quy trình, chưa phải một họ mô hình dự đoán. Mỗi fold phải fit cả preprocessing và selector bằng phần train. Grid/random search dùng metric định trước, refit cấu hình chọn trên train. Nested CV có outer loop đo cả inner search, giảm lạc quan từ chọn cấu hình.

**Calibration** học mapping score → probability từ dữ liệu không dùng để fit cùng base predictions. Sigmoid đơn giản hơn, isotonic linh hoạt nhưng cần đủ mẫu; đánh giá Brier/log loss và reliability. **Threshold** chuyển probability/score thành quyết định theo cost/capacity; tối ưu trong validation. Với posterior calibrated và chỉ C_FP, C_FN, ngưỡng C_FP/(C_FP+C_FN), không mặc định 0.5 cho mọi bài.

**Ứng dụng.** So các mô hình cùng điều kiện, chọn mức cảnh báo spam/rủi ro. **Giới hạn.** Stratification không giải quyết trùng khách hoặc thời gian; test không được mở liên tục để tuning; SD các fold không tự là CI độc lập. LAB-EVAL có nested CV, calibration và threshold minh họa chi phí 5:1 nhưng không xác nhận chi phí nghiệp vụ thật.

# Phân cụm: biểu diễn nào tạo nhóm nào?

## k-means và MiniBatchKMeans

**Mục tiêu/cơ chế.** Tối thiểu Σ||x_i-mu_z_i||². Lặp gán tâm gần nhất và cập nhật mean. Mỗi bước tối ưu một phần, không làm SSE tăng nhưng không bảo đảm global optimum. T vòng brute force khoảng O(Tnkd); bản tensor giáo dục có bộ nhớ trung gian n*k*d nên không dùng mù quáng cho dữ liệu lớn.

**Tham số.** k, n_init, init, max_iter, tol; k-means++ lấy tâm theo xác suất distance², không luôn xa nhất. Cụm rỗng cần xử lý. MiniBatch cập nhật từ mẫu nhỏ để giảm chi phí, đánh đổi độ gần nghiệm. Scale và log biến tiền/tần suất có thể quyết định cấu trúc hơn tên thuật toán.

**Ứng dụng.** Nhóm hành vi khách, dữ liệu dạng compact gần cầu, nén vector. **Giới hạn.** Outlier kéo mean, cụm không lồi/density khác dễ kém, cần chọn k và kiểm tra stability/profile. Không gọi nhóm có spend cao là nhóm có lợi nhuận cao nếu chưa xem profit. LAB-KMEANS có trace, SSE, đối chiếu ARI; LAB-MEDOID có customer profiles theo 3 cụm minh họa.

## PAM, k-medoids, CLARA và CLARANS

**PAM.** Chọn k điểm thật làm medoids, gán theo dissimilarity, xét đổi một medoid bằng non-medoid nếu tổng khoảng cách giảm; dừng khi không còn swap cải thiện. Mean không xuất hiện trong định nghĩa nên dùng được dissimilarity phù hợp hơn một số kiểu dữ liệu. Objective thường tổng distance, khác SSE k-means.

**CLARA** lấy nhiều mẫu, fit medoids trên mẫu rồi tính chi phí các medoids với toàn bộ dữ liệu; giảm chi phí nhưng có thể bỏ nhóm hiếm. **CLARANS** xem các bộ medoid là trạng thái và tìm ngẫu nhiên trong lân cận swap, tránh xét hết mọi lân cận. Số mẫu, kích cỡ mẫu, số lượt/láng giềng điều khiển trade-off.

**Ứng dụng.** Cần đại diện thật như hồ sơ khách/mặt hàng, có outlier hoặc dissimilarity riêng. **Giới hạn.** Matrix pair distances có thể O(n²); PAM full swap đắt; không thể so raw objective với k-means như cùng đơn vị. LAB-MEDOID tự xét swap trên tiny data, không nhận là chạy PAM quy mô hàng triệu điểm.

## Phân cụm phân cấp và linkage

**Agglomerative** bắt đầu n singleton, liên tục gộp cặp tốt theo linkage. **Divisive** bắt đầu một cụm rồi tách. Dendrogram lưu lịch sử, cut theo height hoặc số cụm tạo partition. Height là giá trị tiêu chí gộp, không là xác suất hai nhóm khác nhau.

**Linkage.** Single lấy cặp gần nhất, dễ chaining; complete lấy xa nhất, thích nhóm gọn; average lấy trung bình các cặp; Ward chọn tăng SSE nhỏ nhất, cần Euclidean phù hợp. Không thay distance tùy ý trong Ward mà vẫn giữ diễn giải SSE. Nhiều cài đặt tổng quát dùng O(n²) bộ nhớ hoặc chi phí lớn, nên mẫu đủ đọc dendrogram có thể hợp lý.

**Ứng dụng.** Khám phá cấu trúc nhiều cấp, phân nhóm sản phẩm/khách, so các cấp tổng quát. **Giới hạn.** Gộp sớm thường không hoàn tác, scale/noise tác động; một cut không tự là số nhóm thật. LAB-CLUSTER minh họa dendrogram 60 khách cố định và Ward toàn dữ liệu khách đã biến đổi.

## BIRCH và CHAMELEON

**BIRCH.** CF=(N, LS, SS) tóm tắt số điểm, tổng vector và tổng bình phương chuẩn. Các bộ CF cộng được. Với SS là tổng bình phương chuẩn, tâm và bình phương bán kính là $c=LS/N$ và $R^2=SS/N-\|LS/N\|^2$. CF-tree nén các nhóm nhỏ theo threshold rồi có thể global cluster microclusters. Phù hợp dữ liệu lớn có hình học thuận lợi và cần đọc/nén tăng dần.

**CHAMELEON.** Xây kNN graph, chia thành subclusters, rồi gộp bằng relative interconnectivity và closeness để thích ứng hình dạng/density. Cần graph partition và tiêu chí chuẩn hóa, không tương đương scipy linkage mặc định.

**Ứng dụng/giới hạn.** BIRCH giảm phải giữ toàn điểm nhưng nén có thể mất chi tiết, nhạy order/threshold. CHAMELEON thích hợp nghiên cứu cấu trúc graph địa phương nhưng graph construction/partition có chi phí và tham số riêng. Notebook chạy BIRCH để so cụm khách, không nhận có CHAMELEON đầy đủ. Xem chúng như hai chiến lược khác nhau, nén summary so mô hình graph, không chỉ hai tên thuật toán cho cùng một cây.

## DBSCAN: cụm là vùng mật độ nối được

**Các vai trò.** Điểm lõi (core) có ít nhất min_samples điểm trong lân cận eps, kể cả chính nó. Điểm biên (border) không phải điểm lõi nhưng nằm trong lân cận một điểm lõi. Nhiễu (noise) là điểm chưa được nối thành cụm. Density-reachability đi qua core; density-connected không yêu cầu mọi cặp điểm cách nhau≤eps.

**Các bước.** Duyệt điểm chưa thăm; không core thì noise tạm; core thì mở queue láng giềng; core mới thêm lân cận và border được gán; tiếp tục đến queue rỗng rồi mở cụm tiếp. Một noise tạm có thể về sau thành border; không mở rộng như core chỉ vì nó vừa được gán. Border chung có thể phụ thuộc thứ tự trong trường hợp nhập nhằng.

**Ứng dụng.** Tìm cụm phi lồi hoặc nhóm vị trí, khi không muốn định trước số cụm và cần cho phép có điểm nhiễu. **Tham số/giới hạn.** eps, min_samples, metric/scale; density thay đổi và chiều cao khó chọn một eps. Implementation matrix O(n²), neighbor indexing không luôn đảm bảo O(n log n); sklearn có trường hợp bộ nhớ O(n²). Khi toàn noise/một cụm, silhouette có thể không xác định. LAB-DBSCAN đối chiếu bản tự cài với thư viện trên moons.

## OPTICS: đọc cấu trúc qua nhiều mức mật độ

**Nguyên lý.** Thay vì chỉ tạo một partition ở eps cố định, OPTICS xây ordering dựa lân cận, core distance và reachability distance. Reachability plot thể hiện những vùng có kết nối mật độ khác nhau; muốn có nhãn cuối vẫn cần extraction như eps hoặc xi.

**Ứng dụng.** Khảo sát dữ liệu có cụm mật độ không đồng đều hoặc muốn nhìn cấu trúc nhiều mức trước chọn partition. Min_samples, min_cluster_size, xi hoặc eps extraction đều mang giả định về mức độ cụm cần giữ. Đầu ra ordering không có nghĩa tự động biết số phân khúc thật.

**Giới hạn.** Vẫn cần metric/scale và chịu lời nguyền số chiều; chi phí thực tế phụ thuộc neighbor search và cài đặt, không luôn nhanh hơn DBSCAN. Không chọn cách trích cụm bằng test labels rồi báo ARI như validation độc lập. LAB-CLUSTER so OPTICS trên cùng customerZ và báo số cụm, noise, silhouette khi hợp lệ.

## STING và CLIQUE: ô lưới và không gian con

**STING** phân cấp các ô, giữ count/mean/dispersion hoặc thống kê cần thiết để lọc/truy vấn từ thô xuống mịn. Nhiều phép tính phụ thuộc số ô thay vì quét n điểm sau tiền xử lý, nhưng độ phân giải và giả định thống kê quyết định mức chi tiết. Ranh giới thường bám grid.

**CLIQUE** rời rạc mỗi chiều, tìm dense units 1D, rồi ghép ứng viên cao chiều và tỉa nếu projection không dense. Các ô dense kề được nối thành cụm trong subspace, sau đó mô tả gọn. Tính phản đơn điệu count qua projection giúp giảm không gian tìm, nhưng số chiều/interval vẫn có thể làm bùng nổ.

**Ứng dụng.** Nhóm nhiều chiều khi chỉ một phần feature thể hiện cấu trúc, dữ liệu vị trí có truy vấn lưới. **Giới hạn.** Width/density threshold thay cụm, mất chi tiết gần biên. Bản grid 2D trong LAB-GRID chỉ chọn và nối ô dense, không đủ để nhận là toàn STING/CLIQUE. Phần này giúp đọc nguyên lý và ứng dụng trước khi triển khai hệ tối ưu đầy đủ.

## GMM và EM: phân cụm mềm theo mô hình sinh

**Mô hình.** $p(x)=\sum_k\pi_kN(x|\mu_k,\Sigma_k)$ với weights tổng 1. E-step tính responsibility, posterior component cho từng điểm. M-step cập nhật weights, mean, covariance bằng các trọng số responsibility. Lặp đến log-likelihood ổn định/max_iter.

**Tham số.** K, covariance_type, reg_covar, n_init, tol. Full covariance cho ellipsoids linh hoạt nhưng nhiều tham số; diag/spherical ràng buộc hơn. AIC/BIC cân bằng fit/complexity trong mô hình xác suất, khi so cùng dữ liệu/biểu diễn. EM có thể gặp local optimum hoặc covariance suy biến; regularization và multiple starts quan trọng.

**Ứng dụng.** Phân nhóm mềm, density estimation, dữ liệu gần hỗn hợp ellipsoid. Một điểm có responsibility cho nhiều component, không chỉ nhãn argmax. **Giới hạn.** Gaussian mixture không diễn tả mọi dạng dữ liệu; component không nhất thiết cùng nghĩa cluster nghiệp vụ. LAB-ADVANCED tính một bước EM nhỏ, LAB-CLUSTER so BIC/AIC và convergence trên khách.

## Fuzzy c-means, subspace và constraints

**Fuzzy c-means** tối thiểu Σu_ik^m||x_i-c_k||², m>1 và membership mỗi hàng tổng 1. Luân phiên cập nhật membership từ tỷ lệ khoảng cách và tâm từ trọng số u^m. m nhỏ gần 1 làm cứng, m lớn làm membership đều hơn; điểm trùng tâm cần quy tắc. Membership là mức thuộc theo objective, không mặc định posterior GMM.

**Subspace/projected/biclustering** xử lý các nhóm có feature liên quan khác nhau. Subspace tìm nhóm trong nhiều tập chiều; projected gắn tập chiều cho cụm; biclustering đồng nhóm hàng/cột. PROCLUS dùng medoid và chiều liên quan; CLIQUE dùng dense grid. Global PCA không tự thay tất cả các chiến lược này.

**Constraints.** Must-link bắc cầu tạo component, cannot-link không bắc cầu. Mâu thuẫn trong cùng component làm hệ vô nghiệm. COP-KMeans gán gần nhất thỏa constraint nhưng thất bại theo thứ tự không tự chứng minh mọi nghiệm không có. Ràng buộc đường đi/vật cản cần distance phù hợp. **Ứng dụng.** Kết hợp tri thức miền, nhóm có điều kiện vận hành. **Giới hạn.** Constraint sai làm kết quả sai; liệt kê k^m assignments chỉ hợp mẫu nhỏ. LAB-GRID có minh họa chính xác nhỏ, LAB-ADVANCED có fuzzy loop.

## Silhouette, ARI và đánh giá độ ổn định

**Silhouette** so khoảng cách trung bình trong cụm a với trung bình nhỏ nhất tới cụm khác b: (b-a)/max(a, b). Giá trị lớn phản ánh compact/separated theo metric này; không hoàn toàn phù hợp mọi cụm phi lồi. Cần đủ số cụm, nêu quy tắc singleton/noise của thư viện. Davies-Bouldin thấp, Calinski-Harabasz cao có cách diễn giải objective riêng.

**ARI** so các cặp cùng/khác cụm, điều chỉnh theo mô hình ngẫu nhiên; hoán vị tên nhãn không ảnh hưởng. So với nhãn thật là external evaluation; so với seed khác chỉ là stability thuật toán trên cùng data. Bootstrap kiểm tra thay mẫu, khác thay initialization.

**Ứng dụng.** So representation/tham số để khám phá và kiểm tra độ bền. **Giới hạn.** Không dùng nhãn thật chọn k rồi báo metric như hoàn toàn độc lập; không bỏ nhiều noise mà chỉ báo silhouette đẹp; không gọi elbow là chứng minh k thật. Kết quả nên đi cùng cỡ cụm, profile, khả năng hành động và kiểm chứng nghiệp vụ. LAB-MEDOID/LAB-CLUSTER lưu các bảng khác nhau để tách các câu hỏi này.

# Ngoại lệ và dữ liệu phức tạp

## Quy tắc thống kê, Z-score, IQR và Mahalanobis

**Z-score** đo số độ lệch chuẩn khỏi mean;**IQR** dùng hàng rào quartiles;**MAD** dùng lệch tuyệt đối quanh median. Với dữ liệu đa chiều, Mahalanobis dùng covariance nghịch đảo để đo xa theo hình học ellipsoid, phân biệt điểm xa do tương quan với việc từng cột có cực trị.

**Ứng dụng.** Sàng lọc chất lượng, cảm biến, báo cáo giá trị cần tra nguồn, baseline dễ giải thích. ±3SD có ý nghĩa đặc biệt dưới chuẩn, không áp mọi đuôi nặng. IQR ngoài râu chỉ là flag. Hai cột có giá trị riêng bình thường vẫn có thể bất thường trong quan hệ chung.

**Giới hạn.** Mean/SD bị outlier làm lệch; SD/MAD/IQR có thể 0; covariance có thể suy biến khi d lớn hoặc collinearity. Không winsorize chỉ để đạt normality hoặc tạo score tốt. Với dữ liệu không nhãn, không tính được accuracy của các flag. LAB-OUTLIER giữ đúng giới hạn của Nov 2Temp thiếu thời điểm và đơn vị xác minh.

## kNN outlier và LOF: bất thường tương đối với lân cận

**kNN score** dùng khoảng cách tới điểm thứ k hoặc trung bình khoảng cách k láng giềng. Nó giả định điểm ở vùng thưa hơn là đáng chú ý. Khi density vùng khác nhau, một ngưỡng toàn cục có thể gắn cờ cả một nhóm hợp lệ.

**LOF** dùng khoảng cách tiếp cận (reachability distance) để ổn định lân cận, rồi so mật độ tiếp cận địa phương của điểm với mật độ các láng giềng. LOF lớn hơn 1 thường gợi điểm thưa tương đối so vùng gần. K xác định mức địa phương: quá nhỏ nhạy noise, quá lớn pha trộn các vùng. Score gốc và score/offset trong API có thể khác chiều, nên đọc định nghĩa trước xếp top.

**Ứng dụng.** Rà giao dịch/cảm biến nhiều density. **Giới hạn.** Scale và high-dimension làm láng giềng mất ý nghĩa; đồng thuận LOF với một phương pháp khác chưa xác nhận sai. LOF mặc định fit_predict cho outlier trong mẫu, novelty=True dùng quy tắc chấm điểm mới khác. LAB-OUTLIER báo count và Jaccard, không giả precision khi không có nhãn.

## Isolation Forest: dễ cô lập là khác thường

**Cơ chế.** Mỗi cây lấy một mẫu, chọn ngẫu nhiên đặc trưng và giá trị chia, rồi phân chia tiếp đến khi cô lập điểm hoặc đạt giới hạn. Điểm tách sớm có path ngắn; score tổng hợp chuẩn hóa theo chiều dài đường đi kỳ vọng trong cây ngẫu nhiên. Các feature và split ngẫu nhiên tạo cơ chế khác distance hoặc density tường minh.

**Tham số.** Số cây, sample size, feature subsampling, contamination và seed. Subsample giới hạn chi phí, một số trường hợp giúp giảm masking. Contamination chuyển score thành nhãn theo giả định ngưỡng, không học ra một tỷ lệ gian lận thật chỉ từ input chưa nhãn.

**Ứng dụng.** Triage các điểm cần review trên dữ liệu bảng nhiều chiều, baseline không cần normality từng cột. **Giới hạn.** Cấu trúc chia axis-aligned và feature representation ảnh hưởng kết quả; score không probability gian lận. Cần sensitivity, review và nhãn khi có để đánh giá thật. LAB-OUTLIER vẽ flag cùng dữ liệu nhưng không gọi chúng là lỗi đo đã được xác nhận.

## One-Class SVM và novelty detection

**Ý tưởng.** Học một miền hỗ trợ chứa phần lớn dữ liệu tham chiếu trong không gian kernel, rồi chấm điểm mới theo việc nằm trong/ngoài miền. Thích hợp novelty khi train đại diện normal, tương đối sạch. Nó không giống binary SVM có cả hai lớp nhãn normal/anomaly.

**Tham số.** RBF gamma điều khiển độ cục bộ; nu liên quan giới hạn tỷ lệ lỗi train và tỷ lệ support vectors dưới điều kiện bài toán, không bằng chính xác mọi tỷ lệ outlier dự đoán. Scale rất quan trọng vì kernel dùng khoảng cách. Prediction boundary phải đánh giá theo normal/anomaly thật nếu có nhãn.

**Ứng dụng.** Giám sát quy trình có mẫu normal đáng tin, dữ liệu cảm biến hoặc hồ sơ tham chiếu. **Giới hạn.** Dữ liệu tham chiếu nhiễm bất thường, thay đổi phân phối hoặc số chiều lớn có thể làm miền học không phù hợp; huấn luyện theo kernel còn có thể tốn tài nguyên. LAB-OUTLIER dùng để so cơ chế trong mẫu, không chứng minh novelty deployment có hiệu quả.

## Chuỗi thời gian, forecasting và Welford streaming

**Forecasting.** Tạo lag/rolling từ lịch sử đã biết ở origin, chọn horizon trước, chọn mô hình và seasonal baseline, đánh giá rolling-origin. Với one-step, actual ngày trước có thể đã biết; với cả tháng forecast từ hôm nay, mọi actual tương lai đều chưa có. Direct model theo horizon hoặc recursive dùng prediction bước trước phản ánh đúng giao thức.

**Welford** cập nhật mean/variance khi stream đến mà không giữ toàn bộ dữ liệu: tăng n, tính delta từ mean cũ, cập nhật mean, rồi M2 bằng delta*(x-mean mới). Dùng M2/(n-1) cho sample variance. O(1) trạng thái cho một biến; ổn định hơn một số cách lấy tổng bình phương trừ bình phương tổng trong số thực.

**Ứng dụng.** Nhu cầu bán lẻ, lưu lượng, cảm biến. **Giới hạn.** Ngày không có dòng có thể thiếu ghi nhận, chưa chắc 0; drift có thể đòi cửa sổ/quên dữ liệu cũ; nhãn đến muộn ảnh hưởng monitor. LAB-TIME làm one-step trên ngày có đủ lag và nói rõ quần thể này, không nhận kết quả là forecast nhiều bước cả tháng.

## Sequential pattern mining và k-mer

**Sequential patterns** giữ thứ tự. Một chuỗi chứa A rồi B có support theo số chuỗi chứa mẫu, nếu đề định nghĩa vậy; A xuất hiện nhiều vị trí trong một chuỗi chưa làm support tăng nhiều lần. Giỏ{A, B} bỏ thứ tự, nên không trả lời cùng câu hỏi.

**PrefixSpan** chiếu database theo prefix rồi tăng trưởng suffix;**SPADE** dùng biểu diễn vertical với thông tin thời điểm/vị trí; Apriori-style tạo ứng viên tuần tự và tỉa theo tập con phù hợp. Gap, min/max window, itemset cùng thời điểm và mẫu liên tiếp là các ràng buộc phải định nghĩa rõ.

**Ứng dụng.** Hành trình mua, log sử dụng, chuỗi quy trình. Sinh học dùng k-mer để đếm đoạn liền k ký tự, khác subsequence có gap và khác sequence alignment. **Giới hạn.** Brute-force có thể mũ theo độ dài; không suy chức năng sinh học từ count motif đơn thuần. LAB-SEQUENCE là ví dụ nhỏ tạo để hiểu đếm, mức support và thứ tự, chưa là khai phá hệ gen.

## TF-IDF và khai phá văn bản/web

**Cơ chế.** Tokenization xác định đơn vị; count vector đếm token; TF-IDF giảm ảnh hưởng từ xuất hiện ở nhiều documents. N-grams giữ thứ tự cục bộ, bag-of-words bỏ thứ tự xa. Fit vocabulary, IDF, min_df chỉ trên train rồi transform test. Từ mới bị bỏ không có nghĩa mô hình đã hiểu từ đó.

**Ứng dụng.** Spam, phân nhóm tài liệu, tìm tương tự theo cosine, baseline trước mô hình phức tạp. Linear model/NB có thể hiệu quả trên sparse features. Stemming dùng quy tắc cắt, lemmatization dùng dạng từ/căn cứ ngữ pháp; stopword removal có thể bỏ phủ định. Tiếng Việt cần xử lý từ nhiều âm tiết, không lấy benchmark tiếng Anh làm bằng chứng đã xử lý tiếng Việt.

**Web** content/structure/usage lần lượt khai phá nội dung, liên kết, log hành vi; phải kiểm soát truy cập, provenance và thay đổi endpoint. **Giới hạn.** TF-IDF không tự hiểu ngữ nghĩa toàn diện, ngôn ngữ mới và drift làm giảm chất lượng. LAB-SPAM kiểm soát trùng nội dung rồi fit vectorizer trong CV, không tải tin nhắn riêng lên dịch vụ ngoài.

## Graph clustering, PageRank và recommendation

**Graph** biểu diễn đỉnh/cạnh, trọng số, hướng; degree đếm kết nối, weighted degree tổng weight. PageRank xét mức quan trọng qua cấu trúc links, damping và dangling nodes. Graph clustering có thể tối ưu cut hoặc modularity; greedy modularity tìm cộng đồng theo objective, không bảo đảm ground truth xã hội.

**Recommendation.** Content-based dựa thuộc tính item/user; collaborative dựa tương tác; item-item co-occurrence dùng các giỏ/hành vi chung; hybrid phối hợp. Đầu ra là xếp hạng/gợi ý, cần precision@k/recall@k/NDCG và thiết kế theo time/user, không chỉ fit trên cùng lịch sử.

**Ứng dụng.** Gợi sản phẩm, tìm nhóm mạng, phân tích liên kết. **Giới hạn.** Degree cao có thể chỉ popularity; co-occurrence chưa causal; modularity có resolution limit; cần cold-start, exposure bias, diversity và quyền riêng tư. LAB-GRAPH xây edge từ số giỏ chứa cặp, không nhận đây là graph xã hội thật và chưa báo chất lượng gợi ý đã kiểm chứng độc lập.

## Không gian, ảnh, đa phương tiện và sinh học

**Không gian.** Haversine dùng lat/long radian và mô hình mặt cầu; eps=r/R trong DBSCAN cho bán kính địa lý. Hai điểm gần đường chim bay có thể xa đường đi khi có sông/vật cản; hệ logistics cần graph/cost đường đi. Spatial holdout cần xét nếu dự báo vùng chưa thấy, không chỉ random rows gần nhau.

**Ảnh/âm thanh.** Raw pixels hoặc mẫu sóng có nhiều chiều và quan hệ không gian/thời gian. PCA nén theo variance/reconstruction; biểu diễn học sâu hoặc feature miền có thể phục vụ ngữ nghĩa khác, nhưng cần dữ liệu/đánh giá riêng. Tái tạo ảnh MSE thấp không bảo đảm nhãn đúng.

**Sinh học.** Gene expression clustering có high-dimension, batch effects và metadata; motif, k-mer và alignment có mục tiêu khác nhau. **Ứng dụng/giới hạn.** Phân nhóm vị trí, trích đặc trưng, tìm mẫu để xây giả thuyết. Không chuyển một ví dụ digits/DNA tạo thành bằng chứng lâm sàng hoặc hứa rút ngắn thử nghiệm. LAB-GRAPH/LAB-SEQUENCE là minh họa representation và giới hạn.

# Diễn giải kết quả, ứng dụng và chọn phương án có căn cứ

## Khoảng cách, correlation, copula và divergence hỗ trợ thuật toán

**Khoảng cách** là một phần định nghĩa kNN/clustering/outlier. Euclidean nhấn độ lớn theo scale, cosine nhấn hướng, Jaccard bỏ đồng vắng mặt, Gower phối hợp các kiểu dữ liệu theo trọng số thuộc tính quan sát. Mahalanobis xét covariance nhưng khó khi ước lượng không ổn định. Không dùng metric số cho mã phân loại chỉ vì máy đọc thành int.

**Pearson/Spearman** mô tả tuyến tính/đơn điệu; Spearman là Pearson của ranks, có ties cần quy tắc đúng. **Copula** tách biên/phụ thuộc, Gaussian/Clayton/Gumbel khác hành vi đuôi; tham số không thay cho kiểm tra fit. **Entropy/KL** đo bất định/chênh phân phối; KL không symmetric metric. Chúng hỗ trợ feature analysis, split tree, loss và drift, không phải tất cả đều là thuật toán dự đoán.

**Ứng dụng.** Chọn biểu diễn hợp mục tiêu, đọc dependency rủi ro, so phân phối. **Giới hạn.** Correlation không causal, KL nhạy zero/bin, smoothing thay mô hình, entropy thị phần không xác nhận cạnh tranh hoàn hảo. LAB-DIST/LAB-COPULA có ví dụ số và kiểm tra điều kiện, để tránh học công thức mà sai diễn giải.

## Semi-supervised, active và transfer learning

**Self-training** fit từ nhãn có sẵn, chọn nhãn giả theo confidence, fit lại và lặp. Có thể tận dụng dữ liệu chưa nhãn nếu cấu trúc và score phù hợp; nhãn giả sai tự tin có thể tự củng cố. **Label propagation** dùng graph similarity và giả định nhãn mượt trên graph. Thiếu nhãn không tự đủ lý do chọn bất kỳ thuật toán bán giám sát nào.

**Active learning** chọn điểm để người có chuyên môn gán nhãn, ví dụ uncertainty/diversity; đánh giá trên holdout không bị quy trình chọn nhãn làm lệch. **Transfer learning** tái dùng representation/tham số giữa miền, cần kiểm tra feature/nhãn và distribution shift. Một random split cùng wine chưa là chuyển miền.

**Ứng dụng.** Khi nhãn đắt hoặc muốn tái sử dụng kiến thức sẵn. **Giới hạn.** Cần quy trình gán nhãn, budget và đánh giá savings thực; không kết luận tiết kiệm từ toy score. LAB-ADVANCED chỉ ẩn nhãn wine và chạy self-training để minh họa, chưa kiểm chứng active/transfer trong nghiệp vụ thật.

## Giải thích, fairness, drift và tái lập

**Permutation importance** xáo một cột rồi đo thay score; feature tương quan có thể bù nhau, xáo có thể tạo tổ hợp ngoài phân phối. **Partial dependence/local explanations** giải thích model theo quy tắc, không nhận diện causal effect. Dùng chúng để hiểu hoặc tìm lỗi, tránh biến “model dựa vào biến này” thành “can thiệp biến này gây kết quả đó”.

**Fairness** xét selection rate, TPR/FPR, calibration theo nhóm; chúng có thể xung đột khi base rates khác. Bỏ cột nhạy cảm chưa loại proxy. **Drift** đổi X, P(y), P(y|X) theo các dạng khác; KS/p-value mô tả một phần, nhạy cỡ mẫu và multiple testing. Nhãn thật theo thời gian mới cho biết performance thay ra sao.

**Ứng dụng.** Kiểm tra model trước sử dụng, monitor và quy trình review. **Giới hạn.** Score đẹp chưa cho quyền triển khai tự động; anomaly chưa là fraud; ẩn tên chưa chắc ẩn danh. Ghi data provenance, phiên bản, seed, commit, split, metric và phạm vi để người khác kiểm tra. LAB-RESP có toy fairness riêng, không gán thuộc tính nhạy cảm giả thành bằng chứng xã hội thật.

## Bảng ứng dụng và tiêu chí lựa chọn cuối

|Tình huống|Khởi đầu nên xem|Câu hỏi thẩm định quan trọng|
|---|---|---|
|Spam|TF-IDF + NB/logistic/LinearSVC|Có trùng/người gửi/thời gian xuyên split không?|
|Giá nhà/thuê|Median, OLS/Ridge, forest|Feature biết lúc nào, id lặp/horizon/quần thể nào?|
|Nhóm khách|Log/scale + k-means; so GMM/density|Nhóm có ổn định và dẫn hành động hợp lý không?|
|Giỏ hàng|Apriori/FP-growth/Eclat|Định nghĩa giao dịch, count và null baskets đúng không?|
|Vị trí/đường đi|DBSCAN haversine/graph metric|Radian, bán kính, vật cản và spatial holdout?|
|Cảnh báo bất thường|IQR, LOF, Isolation Forest|Có nhãn, chi phí review, ngưỡng và quy trình xác minh không?|
|Bán hàng nhiều chiều|Warehouse, OLAP, cube, AOI|Grain, khóa, measure cộng được và mẫu số đúng không?|
|Dự báo doanh thu|Seasonal naive, lag+Ridge|Origin/horizon, ngày thiếu và future leakage?|
|Graph/gợi ý|Co-occurrence, community, recommender|Popularity, cold-start, time/user evaluation và privacy?|

**Cách bảo vệ lựa chọn trong bài thi/báo cáo:** nêu loại đầu vào, đầu ra, mục tiêu và giả định → giải thích cơ chế phù hợp → chỉ tham số quyết định và cách chọn trên train/validation → so một phương pháp thay thế → nêu metric cùng failure mode → kết luận theo bằng chứng. Tránh câu “thuật toán X luôn tốt nhất” khi không có định lý áp đúng giả thiết hoặc benchmark đủ phạm vi.

**Nguồn đối chiếu.** Đề cương BMA4002/EMA4002 bản ký 08/2026; bộ slide Chương 1 bổ sung 44 trang và Chương 1-5 của Lê Thanh Hoa; Han, Kamber, Pei,*Data Mining: Concepts and Techniques*, third edition, bản cung cấp copyright 2012; repository Di Wu và cộng sự commit `3104f0c`. API và môi trường thực hành được ghi trong gói. Thuật ngữ/giải thích được biên soạn lại, không chép toàn văn sách; những biến thể chỉ có minh họa nguyên lý đã được ghi rõ.
