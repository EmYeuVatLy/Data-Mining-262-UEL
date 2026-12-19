# Sổ tay đọc code và sử dụng thư viện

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

Câu SQL `SUM(Sales)` sau join đúng khóa phải bằng tổng trước join nếu không lọc dữ liệu. Assertion này không đủ chứng minh mọi dimension label đúng, nhưng bắt được lớp lỗi nhân/mất dòng. Khi thêm WHERE, thay bất biến bằng tổng của tập lọc tương ứng. Distinct counts cần tính đúng trên fact cuối, không cộng các distinct counts của các partition giao nhau.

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

`StandardScaler` dùng quy ước variance ddof=0 khi scale, không phải sample variance ddof=1 dùng trong bài thống kê. Vì vậy nếu kiểm tra `var(ddof=1)` sau scale, không kỳ vọng đúng1 tuyệt đối. Centering sparse phá sparsity, nên dùng cấu hình không center hoặc biểu diễn phù hợp. Scale trong train và apply cùng tham số trên test, không chuẩn hóa test độc lập.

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

`TfidfVectorizer(min_df=2,ngram_range=(1,2),sublinear_tf=True)` giữ từ/ngram có mặt ở ít nhất hai documents train, dùng unigram và bigram, giảm ảnh hưởng lặp token bằng biến đổi log tần suất. Output sparse có số cột bằng vocabulary học. Không cho test tạo từ vựng; từ mới bị bỏ không chứng minh mô hình hiểu được từ đó.

`MultinomialNB(alpha=1)` làm trơn likelihood cho feature không âm; TF-IDF là cách dùng thực hành phổ biến nhưng diễn giải generative counts cần thận trọng. `BernoulliNB` coi presence/absence và có tham số binarize. `GaussianNB` nhận dữ liệu dense theo giả định Gaussian trong lớp. Cần đọc classes_ để biết cột predict_proba nào thuộc positive, không mặc định mọi mô hình trả cột1 là nhãn nghiệp vụ mong muốn.

`LogisticRegression(C=...)` dùng C nghịch mức điều chuẩn theo cấu hình thư viện. `LinearSVC` trả decision_function, không trực tiếp predict_proba. `SGDClassifier(loss='log_loss')` có thể học tăng dần, nhưng optimizer và alpha khác logistic solver. Thay chúng không chỉ đổi tốc độ; cần kiểm tra hội tụ và CV ở cùng mục tiêu.

## Cây, forest, boosting và MLP

`DecisionTreeClassifier(max_depth=...,min_samples_leaf=...)` giới hạn độ sâu và số mẫu tối thiểu ở lá. Không phải mọi max_depth lớn hơn đều xấu; lựa chọn dựa dữ liệu và validation. `export_text` in các điều kiện của cây đã fit, có thể truncate theo độ sâu; đọc một bản in bị cắt không có nghĩa đã thấy toàn mô hình.

RandomForestClassifier/Regressor có n_estimators là số cây; min_samples_leaf điều khiển độ mượt từng cây. n_jobs=2 của forest giá nhà giới hạn song song trong bài, không là tham số thống kê tối ưu. BaggingClassifier bootstrap base estimators; AdaBoostClassifier và GradientBoostingClassifier có cơ chế khác, không gọi chung “tăng số cây” mà bỏ ý nghĩa cập nhật.

`MLPClassifier(hidden_layer_sizes=(16,),solver='lbfgs',max_iter=3000)` có một lớp ẩn16 units. Max_iter là giới hạn optimizer theo solver, không luôn đồng nghĩa số epoch như loop NumPy. L-BFGS phù hợp ví dụ nhỏ nhưng không phản ánh mọi cách train mạng lớn. Nếu chưa hội tụ, cần kiểm tra warning, scale và cấu hình, không tăng max_iter vô hạn rồi coi vấn đề đã giải quyết.

## PCA và các phương pháp phân cụm

`PCA(n_components=2)` học hai hướng trên dữ liệu được đưa vào. `explained_variance_ratio_` có mẫu số tổng variance cùng biểu diễn, nên so PCA có scale và không scale là so hai câu hỏi. `inverse_transform` tái tạo về không gian đầu vào PCA; nếu trước đó StandardScaler riêng, còn phải inverse scaler để về đơn vị gốc khi cần.

`KMeans(n_clusters=k,n_init=10,random_state=42)` chạy nhiều khởi tạo; khi truyền ma trận tâm cụ thể và n_init=1, bài tự cài và thư viện bắt đầu cùng tâm. `inertia_` là SSE theo khoảng cách Euclidean và không thay silhouette. `AgglomerativeClustering(linkage='ward')` có điều kiện metric riêng. `GaussianMixture` dùng fit_predict cho nhãn cứng nhưng còn responsibility qua predict_proba, BIC/AIC và convergence flag.

DBSCAN có eps,min_samples,metric và thuật toán neighbor search; eps có đơn vị của metric, ví dụ radian với haversine. OPTICS dùng min_cluster_size có thể là tỷ lệ, cần phân biệt với count theo API. Birch nén qua CF-tree rồi gán global clusters. Mọi phương pháp đều phụ thuộc representation; không bỏ qua bước chọn feature vì đã có tên thuật toán mạnh.

## mlxtend: giao dịch, frequent patterns và rules

TransactionEncoder học tập item từ danh sách giỏ rồi trả ma trận Boolean theo cột item. Trong bài bakery, set loại item lặp trong cùng giỏ, không loại hai giao dịch giống nhau nếu đó là hai lần mua thật. `apriori`/`fpgrowth` với use_colnames=True trả support và frozenset itemsets. Số pattern có thể rất lớn khi giảm ngưỡng; đừng giảm tới gần0 mà không xét tài nguyên.

`association_rules` cần bảng frequent itemsets chứa support cần thiết để tính các mẫu số. Nếu chỉ giữ maximal patterns rồi đưa vào như bảng đầy đủ, nhiều rules không tính được đúng. Với mlxtend 0.23.4, notebook truyền `num_itemsets=len(encoded)` rõ ràng. Kết quả antecedents/consequents là frozenset, chỉ chuyển thành chuỗi để hiển thị/xuất CSV, không làm mất cấu trúc trước khi cần kiểm tra tập con.

Khi so Apriori/FP-growth, ánh xạ itemset→support loại ảnh hưởng thứ tự dòng. So số hàng bằng nhau chưa đủ vì hai tập pattern khác nhau có thể cùng cỡ. Kiểm tra cả keys và giá trị support, rồi chọn một rule đếm lại nAB/nA/nB. Các assertion này bảo vệ đúng ý nghĩa bài toán hơn việc chỉ thấy code không có exception.

## NetworkX, nguồn dữ liệu và lưu kết quả

`nx.Graph` là graph vô hướng đơn; `add_edge` với một cặp có sẵn cập nhật thuộc tính chứ không tự tạo parallel edge. Trong notebook, nếu edge đã có thì tăng weight, nếu chưa thì khởi tạo1. Degree có tham số weight để tổng trọng số; degree không weight đếm số láng giềng. `greedy_modularity_communities` trả các tập node theo objective modularity, cần giữ vai trò của edge weight.

`Path` xử lý đường dẫn theo hệ điều hành; `/` ghép thành phần đường dẫn không là phép chia số trong ngữ cảnh này. `zipfile` đọc/giải nén ZIP; trước khi giải nén cần kiểm tra resolved path nằm trong thư mục đích. `urllib.request` tải snapshot public; lỗi mạng cần thông báo hoặc phương án ZIP, không đổi dữ liệu âm thầm. `json` ghi phiên bản và cấu hình giúp truy vết lần chạy.

Lưu CSV với index=False khi index không là một biến dữ liệu. Lưu hình trước khi đóng figure. Một mô hình serialize có thể phụ thuộc phiên bản và không nên load artifact không tin cậy; notebook này ưu tiên tái tạo từ code/dữ liệu thay vì yêu cầu tải một đối tượng thực thi bên ngoài. README và data manifest giải thích nguồn, cấu trúc và giới hạn để người khác chạy lại có kiểm soát.

## Bài thực hành đọc code có lời giải

Bài 1: cho y shape (100,1), prediction shape (100,), hiệu có shape gì? Đáp án (100,100), vì broadcasting từ phải; cần ravel hoặc reshape cả hai về cùng biểu diễn có chủ đích trước tính loss. Bài 2: vì sao `X.iloc[train_idx]` khác `X.loc[train_idx]` khi index không liên tục? Vì một bên theo vị trí, một bên theo nhãn. Bài 3: `best_score_=-120000` với scoring neg_mean_absolute_error diễn giải MAE=120000 theo đơn vị y, không là lỗi âm.

Bài 4: sau one-hot có 50 cột nhưng danh sách cũ có8, ghép coefficient với tên cũ có đúng không? Không; lấy tên đầu ra của transformer và kiểm tra thứ tự. Bài 5: hai lần PCA khác dấu vector có chứng minh sai không? Không nếu cùng không gian và reconstruction phù hợp. Bài 6: fit imputer chỉ train, rồi fit scaler trên cả train+test có còn leakage không? Có; mọi phép học từ phân phối phải giữ cùng kỷ luật.
