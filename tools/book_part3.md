# Hồi quy và dự báo

## Mô hình, giả định và ý nghĩa của hệ số

Hồi quy dự đoán đại lượng số. Với mô hình tuyến tính $\hat y_i=b+\sum_jw_jx_{ij}$, least squares tối thiểu tổng bình phương phần dư. Tuyến tính nghĩa là tuyến tính theo tham số; có thể dùng x² hoặc spline làm đặc trưng mà vẫn tuyến tính theo hệ số. Polynomial không tự là mô hình kinh tế đúng; ngoại suy ngoài miền quan sát có thể tăng nhanh vô lý.

Để dự đoán, giả định quan trọng là quan hệ đủ ổn định giữa tập huấn luyện và môi trường dùng. Để suy luận hệ số bằng công thức cổ điển, cần thêm điều kiện về ngoại sinh, cấu trúc sai số, rank và cách lấy mẫu. Heteroskedasticity không làm tự động mọi dự đoán vô dụng, nhưng làm sai standard error cổ điển và ảnh hưởng hiệu quả. Phần dư không có trung bình 0 trên tập kiểm tra có thể chỉ drift hoặc mô hình thiếu hệ số chặn, không được kết luận một nguyên nhân duy nhất.

Multicollinearity làm hệ số không ổn định: sqft_above + sqft_basement gần hoặc bằng sqft_living trong dữ liệu nhà. Giữ cả ba có thể ít ảnh hưởng dự đoán đã điều chuẩn nhưng không diễn giải hệ số riêng như hiệu ứng giữ các thành phần khác không đổi nếu cấu trúc đại số không cho phép. VIF dựa vào hồi quy một đặc trưng theo các đặc trưng khác; VIF cao là tín hiệu chẩn đoán theo mục tiêu, không là quy tắc tự động xóa cột.

## Loss, độ đo và mô hình đối chứng

MAE=$n^{-1}\sum_i|y_i-\hat y_i|$ có cùng đơn vị y, ít nhạy cực trị hơn RMSE. RMSE=$\sqrt{n^{-1}\sum_i(y_i-\hat y_i)^2}$ phạt mạnh lỗi lớn. $R^2=1-\sum e_i^2/\sum(y_i-\bar y_{test})^2$ có thể âm trên tập kiểm tra nếu mô hình kém mô hình đối chứng dùng trung bình tập kiểm tra về mặt định nghĩa độ đo. Không nhầm mô hình đối chứng độ đo này với một mô hình được phép nhìn trung bình tập kiểm tra khi triển khai.

Mô hình đối chứng median tập huấn luyện tối ưu MAE hằng số; mean tập huấn luyện tối ưu squared error hằng số. So MAE của mô hình với mô hình đối chứng phù hợp và kiểm tra lỗi theo nhóm giá/khu vực, không chỉ R². MAPE không định nghĩa tốt khi y=0 và thiên lệch theo mức giá; không dùng vì dễ diễn đạt phần trăm mà bỏ điều kiện. Log-target cần xử lý retransformation bias khi muốn kỳ vọng theo đơn vị gốc.

## Dự báo theo thời gian và prediction interval

Holdout thời gian trả lời khả năng dự báo giai đoạn sau trong cùng quá trình. Chia random có thể cho điểm đẹp do tập huấn luyện thấy mọi thời kỳ, không trả lời tương lai. Cần tách theo ngày hoặc nhóm phù hợp, tránh cùng thực thể xuyên split nếu mục tiêu là thực thể mới. LAB-REG chỉ giữ lần bán cuối mỗi id và chia theo ngày duy nhất; lựa chọn này thay đổi quần thể và được công bố.

Prediction interval bao phủ giá trị cá thể mới, rộng hơn khoảng tin cậy cho trung bình có điều kiện. Công thức OLS cổ điển cần giả định; quantile regression học các quantile nhưng cần kiểm tra crossing và coverage. Conformal split tạo khoảng từ quantile phần dư trên calibration độc lập dưới exchangeability; bảo đảm đó không tự áp cho chuỗi thời gian drift. Không lấy ±1.96*RMSE và gọi là khoảng tin cậy 95% trong mọi bài.

Ví dụ giả định tập huấn luyện y=(100,200,300). Mô hình đối chứng median=200. Nếu tập kiểm tra=(150,500), dự đoán hằng (200,200), MAE=(50+300)/2=175, RMSE≈215.06. Hai độ đo khác nhau vì lỗi lớn được bình phương. Lời giải này dùng để kiểm tra định nghĩa, không là kết quả trên bản dữ liệu cố định nhà.

## Tự kiểm tra và vận dụng

Giải thích vì sao R² âm là hợp lệ: SSE lớn hơn SST. Bài lỗi: dùng `price_per_sqft=price/sqft_living` làm đặc trưng để dự báo price là rò rỉ thông tin trực tiếp từ y. Bài vận dụng: so ridge, forest và mô hình đối chứng trên cùng tập huấn luyện/tập kiểm tra trong LAB-REG, đọc phần dư theo predicted price và vùng. Nếu tăng giá trị model nhờ biết ngày tương lai, cần chứng minh ngày đó thực sự biết tại thời điểm sử dụng, không chỉ xuất hiện trong tệp.

# Đánh giá, chọn mô hình và giới hạn thống kê

## Thiết kế split trước khi chọn độ đo

IID holdout giả định tập kiểm tra đại diện các điểm mới độc lập cùng phân phối. Stratification giữ tỷ lệ lớp gần nhau, không giải quyết trùng văn bản, khách lặp hoặc phụ thuộc thời gian. Chia theo nhóm tách thực thể; chia theo thời gian tách tương lai. Một bài có thể cần cả hai, ví dụ dự báo tương lai trên khách mới: phải thiết kế riêng thay vì chọn ngẫu nhiên một splitter tiện có.

Cross-validation chia tập huấn luyện thành các phần chia; từng vòng fit toàn pipeline trên phần chia tập huấn luyện rồi đánh giá phần chia tập thẩm định. Lựa chọn siêu tham số trên các điểm đánh giá CV chọn hyperparameter. Outer CV đánh giá cả quy trình inner lựa chọn siêu tham số; nếu chỉ báo điểm đánh giá tốt nhất của inner search, selection làm lạc quan. Sau khi thiết kế xong, fit quy trình trên toàn tập huấn luyện và chỉ một lần đánh giá tập kiểm tra cuối. Nếu đã dùng tập kiểm tra để sửa nhiều lần, cần công bố hoặc lập holdout mới.

## Confusion matrix và độ đo phân loại

Đặt lớp quan tâm là positive. TP dự đoán dương đúng; FP dương nhầm; FN bỏ sót; TN âm đúng. Độ chuẩn xác=TP/(TP+FP), độ bao phủ=TP/(TP+FN), specificity=TN/(TN+FP), F1=2PR/(P+R). Nếu mẫu số 0, thư viện cần quy tắc và người đọc cần biết lớp nào không được dự đoán. Độ chính xác phân loại=(TP+TN)/n, balanced độ chính xác phân loại là trung bình độ bao phủ các lớp. Macro bình quân mỗi lớp ngang nhau, weighted theo số mẫu, micro gộp các đếm; không dùng lẫn tên.

Ví dụ TP=8,FP=2,FN=4,TN=86. Độ chính xác phân loại=94%, độ chuẩn xác=0.8, độ bao phủ=2/3, F1=8/11≈0.7273. Độ chính xác phân loại cao che một phần ba dương thật bị bỏ sót. Khi positive rate đổi, độ chuẩn xác có thể đổi ngay cả giữ TPR/FPR. ROC vẽ TPR theo FPR khi đổi ngưỡng; PR vẽ độ chuẩn xác theo độ bao phủ và thể hiện tỷ lệ nền rõ hơn trong bài hiếm.

ROC-AUC đo khả năng xếp hạng dương trên âm với cách xử lý tie, không trực tiếp cho chất lượng tại ngưỡng triển khai. Average độ chuẩn xác của scikit-learn tổng hợp độ chuẩn xác theo bước độ bao phủ, khác nhất thiết với trapezoidal PR-AUC. Multiclass AUC cần chỉ định one-vs-rest/one-vs-one và averaging. Model điểm đánh giá chỉ cần giữ thứ tự cho AUC, nhưng calibration cần độ lớn xác suất đúng nghĩa.

## Ngưỡng, calibration và chi phí

Nếu xác suất hậu nghiệm được hiệu chuẩn và chỉ xét chi phí FP=C_FP, FN=C_FN, dự đoán dương khi $p>C_{FP}/(C_{FP}+C_{FN})$ trong mô hình đơn giản không có chi phí khác. Với chi phí FN=5,FP=1, ngưỡng lý thuyết 1/6. Nếu điểm đánh giá chưa calibrated hoặc còn năng lực xử lý cảnh báo/chi phí theo nhóm, phải tối ưu trên tập thẩm định theo mục tiêu cụ thể. Ngưỡng 0.5 không có địa vị tối ưu phổ quát.

Calibration hỏi trong những điểm dự đoán p≈0.7, có khoảng 70% dương không. Brier điểm đánh giá là trung bình $(p-y)^2$; log loss phạt tự tin sai mạnh. Reliability curve phụ thuộc bin và cỡ mẫu. Sigmoid/isotonic calibration cần tập hoặc phần chia không dùng để fit cùng base predictions. Isotonic linh hoạt nhưng dễ quá khớp khi ít dữ liệu. Bài LAB-EVAL minh họa sigmoid calibration và chọn ngưỡng trên phần tập thẩm định bên trong tập huấn luyện spam.

## Biến thiên, bootstrap và multiple comparisons

Một seed không đo toàn bộ bất định. CV các phần chia phụ thuộc vì tập huấn luyện overlap, nên SD các phần chia không tự thành standard error độc lập. Bootstrap cần lấy theo đơn vị độc lập: nếu khách có nhiều dòng, bootstrap dòng phá cấu trúc. Với chuỗi thời gian cần block/bootstrap có giả định thích hợp. Không báo khoảng tin cậy bằng công thức IID khi dữ liệu phụ thuộc mà không giải thích.

So nhiều mô hình, nhiều đặc trưng hoặc hàng triệu luật làm tăng khả năng kết quả tốt tình cờ. Holdout độc lập, nested CV, chỉnh kiểm định nhiều giả thuyết và replication giúp kiểm soát ở các mục tiêu khác nhau. Không chọn một độ đo tốt sau khi xem mọi độ đo rồi gọi là độ đo định trước. Learning curve giúp phân biệt tập huấn luyện/tập thẩm định error theo lượng tập huấn luyện; nếu cả hai kém có thể bias cao, nếu tập huấn luyện rất tốt và tập thẩm định kém có thể phương sai hoặc shift, cần kiểm tra thay vì quy kết duy nhất.

## Bài tập có lời giải

Nếu mô hình luôn âm trong 1000 mẫu có 10 dương: độ chính xác phân loại=0.99, độ bao phủ=0, F1=0 theo quy tắc thông dụng. Nếu fit TF-IDF toàn bộ tin nhắn rồi split, vocabulary và IDF đã nhìn tập kiểm tra nên rò rỉ thông tin dù không dùng nhãn. Nếu hai mô hình có CV 0.90 và 0.91 trên mẫu nhỏ, chưa đủ tuyên bố 0.91 luôn tốt hơn; cần xét cùng split, biến thiên, chi phí và độ bền. Trong LAB-EVAL giải thích vì sao ngưỡng được chọn chỉ từ tập thẩm định tập huấn luyện và không mở lại tập kiểm tra để tối ưu tiếp.

# Phân cụm từ phân hoạch đến mật độ

## Mục tiêu không giám sát và độ tương đồng

Clustering nhóm đối tượng theo tiêu chuẩn similarity/mục tiêu đã chọn. Không có một phân hoạch “thật” duy nhất cho mọi nhiệm vụ. Khách giống theo tần suất mua có thể khác theo loại hàng hoặc giá trị. Thiết kế đặc trưng, thang đo và độ đo là một phần định nghĩa cụm. Không dùng nhãn thật để chọn k rồi báo external độ đo như một kiểm chứng hoàn toàn độc lập.

k-means tối thiểu $J=\sum_i\|x_i-\mu_{z_i}\|^2$. Với nhãn cố định, trung bình là tâm tối ưu; với tâm cố định, gán về tâm gần nhất tối ưu. Hai bước không làm J tăng nên hội tụ về điểm dừng trong điều kiện hữu hạn thích hợp, nhưng không bảo đảm nghiệm tối ưu toàn cục. Một vòng Lloyd brute force tốn O(nkd), T vòng khoảng O(Tnkd), ngoài chi phí khởi tạo và lưu trung gian.

Ví dụ sáu điểm (0,0),(0,2),(2,0),(8,8),(8,10),(10,8), tâm đầu (0,0),(8,8). Bước gán chia đúng hai nhóm ba điểm; tâm mới (2/3,2/3) và (26/3,26/3). Trong nhóm đầu, bình phương khoảng cách là 8/9,20/9,20/9, tổng 16/3; nhóm thứ hai như vậy nên SSE=32/3. Lần gán tiếp giữ nguyên và dừng. LAB-KMEANS kiểm tra SSE và adjusted Rand so thư viện.

k-means++ chọn tâm theo xác suất tỷ lệ khoảng cách bình phương tới tâm gần nhất đã chọn; không phải luôn chọn điểm xa nhất. Multiple starts giảm rủi ro nghiệm xấu; MiniBatchKMeans dùng minibatch để giảm chi phí trên n lớn nhưng nghiệm có thể khác. Cụm rỗng cần quy tắc tái khởi tạo/giữ tâm, và quy tắc có thể khác giữa cài đặt.

## k-medoids, PAM, CLARA và CLARANS

Medoid là một quan sát thật tối ưu tổng dissimilarity tới các điểm cùng cụm; có thể dùng độ đo khác Euclidean. PAM xây/gán các medoid và xét swaps medoid/non-medoid cải thiện objective. Không so trực tiếp giá trị objective tổng khoảng cách của PAM với SSE của k-means như cùng đơn vị. LAB-MEDOID liệt kê mọi swap trên tiny data, dừng khi không có cải thiện.

CLARA chạy k-medoids trên nhiều mẫu rồi đánh giá medoids trên toàn dữ liệu để mở rộng theo n; có thể bỏ nhóm nhỏ không lọt mẫu. CLARANS tìm ngẫu nhiên trên đồ thị các bộ medoid và các lân cận swap để giảm việc xét toàn bộ; số lần khởi động và số láng giềng điều khiển đánh đổi. Đây là thuật toán tìm kiếm khác nhau, không phải chỉ đổi random_state của k-means.

## Phân cấp, BIRCH và CHAMELEON

Agglomerative bắt đầu mỗi điểm một cụm và gộp dần; divisive bắt đầu một cụm rồi tách. Single linkage dùng khoảng cách cặp gần nhất, dễ chaining; complete dùng xa nhất, thiên cụm gọn; average dùng trung bình các cặp; Ward tối thiểu tăng SSE và cần khoảng cách Euclidean thích hợp. Dendrogram height là độ bất tương đồng/tiêu chí gộp, không phải xác suất hai nhóm khác nhau.

Khoảng cách toàn cặp và linkage tổng quát có thể tốn O(n²) bộ nhớ, một số chiến lược thời gian cao hơn tùy implementation. BIRCH nén các nhóm con bằng clustering đặc trưng CF=(N,LS,SS), trong đó LS tổng vector, SS tổng bình phương chuẩn theo quy ước. CF cộng được nên tính centroid và radius mà không lưu từng điểm; ngưỡng và thứ tự nạp ảnh hưởng CF-tree. Có thể dùng global clustering trên microclusters.

CHAMELEON xây graph kNN, phân hoạch thành subclusters rồi gộp theo relative interconnectivity và relative closeness, nhằm thích ứng hình dạng/mật độ. Cần graph construction, partitioner và các tiêu chí chuẩn hóa, không thể gọi linkage Euclidean thông thường là CHAMELEON. Tài liệu dùng nó để so chiến lược, chưa có bộ dữ liệu đối chiếu triển khai đầy đủ trên bản dữ liệu cố định vì mục tiêu thí nghiệm chính là phân cụm bảng quy mô nhỏ và mật độ; việc thiếu triển khai được ghi trong ma trận.

## DBSCAN và OPTICS

Với eps, $N_\epsilon(p)$ là lân cận đóng gồm p. Điểm lõi có ít nhất min_samples điểm; điểm biên không điểm lõi nhưng nằm trong lân cận của điểm lõi; nhiễu chưa được nối vào cụm. Density-reachability có hướng khi đi từ điểm lõi qua chuỗi điểm lõi; density-connected thông qua một điểm lõi gốc chung. Hai điểm biên gần nhau không tự nối hai cụm nếu không có đường điểm lõi phù hợp.

Thuật toán duyệt điểm chưa thăm; nếu không điểm lõi đánh dấu nhiễu tạm, nếu điểm lõi mở queue láng giềng và mở rộng qua các điểm lõi. Điểm biên từng nhiễu có thể được gán sau. LAB-DBSCAN dùng distance matrix O(n²) và đối chiếu ARI=1 trên moons. Cài có index lân cận có thể tốt hơn trong điều kiện thuận lợi; scikit-learn DBSCAN vẫn có trường hợp bộ nhớ O(n²), không tuyên bố luôn O(n log n).

OPTICS tính điểm lõi distance và reachability ordering để biểu diễn cấu trúc nhiều mức mật độ. Ordering không tự là một phân hoạch cuối; cần xi extraction hoặc eps extraction. Mật độ rất khác nhau, chiều cao và chọn độ đo vẫn là thách thức. Silhouette chỉ trên non-noise cần báo k và tỷ lệ nhiễu; không được loại phần khó rồi chỉ báo độ đo đẹp của phần còn lại.

## Đánh giá và độ ổn định

Silhouette của i dùng a(i) là khoảng cách trung bình trong cụm, b(i) là trung bình nhỏ nhất tới cụm khác: $s(i)=[b(i)-a(i)]/\max(a(i),b(i))$. Cần ít nhất hai cụm và không phải mỗi điểm một cụm. Giá trị cao phù hợp mục tiêu compact/separated của độ đo đang dùng; có thể đánh giá không tốt cụm phi lồi dù cấu trúc nghiệp vụ có ích. Davies-Bouldin càng thấp thường càng tốt theo tiêu chí scatter/separation; Calinski-Harabasz càng cao theo tỷ lệ giữa/trong cụm, không so tùy tiện giữa representation khác nhau.

ARI so hai partitions có điều chỉnh cơ hội ngẫu nhiên, bất biến hoán vị nhãn. Nếu không nhãn chuẩn đối chiếu, so các seed cho thấy độ ổn định thuật toán, không là độ chính xác phân loại. Bootstrap stability kiểm tra độ bền với lấy mẫu, khác seed stability. Elbow chỉ là heuristic; khi không có khuỷu rõ, không được ép hình để tuyên bố k tối ưu. Đánh giá cuối cần profile, actionability và kiểm nghiệm tác động ngoài độ đo hình học.

## Bài tập và lời giải

Bài tính: với a=2,b=5, silhouette=0.6; với a=5,b=2 là -0.6. Bài lỗi: DBSCAN ra toàn nhiễu, tính silhouette sẽ không hợp lệ; phải báo không xác định và xem lại eps/độ đo, không đổi nhãn nhiễu thành nhiều cụm giả. Vận dụng: LAB-MEDOID giữ k=3 để profile khách; hãy thử k khác và giải thích thay đổi hành vi, không chỉ in một điểm đánh giá.

# Phân cụm nâng cao: mô hình, lưới và ràng buộc

## GMM và thuật toán EM

GMM giả $p(x)=\sum_{k=1}^K\pi_k\mathcal N(x\mid\mu_k,\Sigma_k)$, với pi không âm tổng 1. Một điểm có xác suất hậu nghiệm responsibility cho mọi component, không chỉ nhãn cứng. E-step tính $r_{ik}=\pi_kN(x_i\mid\mu_k,\Sigma_k)/\sum_l\pi_lN(x_i\mid\mu_l,\Sigma_l)$. M-step cập nhật $N_k=\sum_i r_{ik}$, $\pi_k=N_k/n$, $\mu_k=\sum_i r_{ik}x_i/N_k$, hiệp phương sai là trung bình có trọng số quanh mean mới.

EM không giảm hàm hợp lý trong điều kiện cập nhật chính xác, nhưng có nghiệm tối ưu cục bộ và hiệp phương sai suy biến nếu component ôm một điểm. Điều chuẩn hiệp phương sai, nhiều khởi tạo và kiểm tra sự hội tụ cần thiết. AIC=2p-2logL, BIC=p log n-2logL cân bằng độ khớp với số tham số dưới giả định mô hình; chọn BIC thấp không chứng minh số phân khúc thật. LAB-ADVANCED tính một bước EM đối xứng trên (-2,-1,1,2); LAB-CLUSTER fit GMM nhiều K và báo BIC/AIC.

Fuzzy c-means tối thiểu $\sum_{ik}u_{ik}^{m}\|x_i-c_k\|^2$ với m>1, tổng membership mỗi dòng=1. Membership cập nhật theo tỷ lệ khoảng cách, tâm là trung bình trọng số u^m. m gần1 thiên cứng, m lớn làm membership đều hơn. Membership fuzzy không tự là xác suất sinh dữ liệu; không dùng thay xác suất hậu nghiệm GMM khi tính risk kỳ vọng nếu không có lý do.

## STING, CLIQUE và subspace

STING chia không gian thành ô phân cấp, lưu số đếm và thống kê từng ô, lọc từ cấp thô tới mịn theo điều kiện truy vấn/mật độ. Ranh giới cụm bám cấu trúc ô và phụ thuộc độ phân giải. CLIQUE rời rạc từng chiều, tìm các đặc units trong subspaces bằng Apriori theo chiều, nối đặc units kề nhau rồi tạo mô tả gọn. Mọi projection của một đặc unit cao chiều có số đếm không nhỏ hơn nên có thể prune ứng viên.

LAB-GRID minh họa nối ô dày 2D; nó không có toàn bộ subspace enumeration/minimal description của CLIQUE và không lưu thống kê nhiều cấp của STING. Việc phân biệt này quan trọng: một plot ô màu không đủ chứng minh đã cài hai thuật toán gốc. Người học có thể bổ sung thí nghiệm sau khi hiểu ba bước khác nhau: discretize, chọn đặc units, nối và mô tả.

Subspace clustering tìm các cụm trong các tập chiều khác nhau; projected clustering gán subspace đặc trưng cho từng cụm; biclustering tìm nhóm hàng/cột đồng thời. Một global PCA không tương đương cả ba. PROCLUS dùng medoid và chiều liên quan theo cụm; CLIQUE dùng grid và mật độ trong các subspace. Nhiều tổ hợp chiều tạo kiểm định nhiều giả thuyết và chi phí mũ, cần giới hạn và tiêu chí ổn định.

## Ràng buộc và đồ thị

Must-link bắc cầu tạo component: A phải cùng B, B cùng C thì A cùng C. Cannot-link không bắc cầu. Nếu một cannot-link nằm trong cùng must-link component, hệ vô nghiệm. COP-KMeans gán từng điểm vào cụm gần nhất thỏa constraints và có thể thất bại nếu không có gán hợp lệ theo thứ tự, khác chứng minh không có nghiệm toàn cục. LAB-GRID liệt kê gán của ít component để có nghiệm chính xác mẫu nhỏ, chi phí $k^m$ nên không áp quy mô lớn.

Ràng buộc không gian như vật cản làm khoảng cách đường đi khác Euclidean; phải mô hình hóa graph đường đi hoặc khoảng cách tránh vật cản. Không ghép hai bờ sông chỉ vì tọa độ gần nếu tuyến vận chuyển không qua được. Graph clustering lại quan tâm connectivity, cut hoặc modularity. Modularity so số cạnh trong cộng đồng với null model, có resolution limit và phụ thuộc thuật toán; một community không tự là nhóm xã hội có ý nghĩa đã được xác nhận.

## Bài tập và lời giải

Trong GMM hai component có hàm hợp lý lần lượt 0.2,0.1 và xác suất tiên nghiệm 0.5,0.5: responsibility component1=2/3. Nếu xác suất tiên nghiệm đổi 0.2,0.8 thì responsibility=0.04/(0.04+0.08)=1/3. Bài lỗi: so u fuzzy với xác suất calibrated là đánh đồng mục tiêu. Vận dụng: thêm 8 chiều nhiễu vào moons như LAB-GRID, giải thích silhouette full giảm dù cấu trúc subspace 2D giữ nguyên.

# Phát hiện ngoại lệ

## Loại ngoại lệ và nguồn bằng chứng

Global điểm ngoại lệ khác phần lớn toàn bộ tập; contextual điểm ngoại lệ chỉ khác trong bối cảnh, ví dụ doanh thu mùa thấp điểm so với cùng mùa; collective điểm ngoại lệ là tập/chuỗi bất thường dù từng điểm không khác. Nhiễu là sai số hoặc biến thiên không quan tâm theo mục tiêu, nhưng không phải mọi nhiễu luôn vô nghĩa và mọi điểm ngoại lệ luôn chính xác. Cần tra nguồn trước quyết định sửa, giữ, cảnh báo hoặc điều tra [@han, ch. 12].

Supervised anomaly detection cần nhãn và có thể là classification hiếm. Unsupervised giả đa số có cấu trúc bình thường, không cần nhãn nhưng không tự có độ chuẩn xác. Novelty detection học normal tập huấn luyện sạch hơn và chấm điểm mới; điểm ngoại lệ detection trong mẫu tìm những điểm khác phần còn lại. Quy tắc dùng LOF với novelty=True khác fit_predict mặc định; không sử dụng điểm đánh giá trên tập huấn luyện như hoàn toàn tương đương điểm mới.

## Phương pháp thống kê và proximity

Z-score và IQR dễ diễn giải một chiều nhưng có thể bỏ điểm ngoại lệ nhiều chiều: điểm (5,5) có thể từng cột hợp lệ nhưng sai tương quan của dữ liệu gần y=x hoặc y=-x. Mahalanobis đo khoảng cách theo hiệp phương sai, nhạy ước lượng và giả định ellipsoid. Gaussian density-based điểm đánh giá cần kiểm tra mô hình; đuôi nặng tạo nhiều cảnh báo dù không lỗi.

kNN distance lấy khoảng cách tới láng giềng thứ k hoặc trung bình k láng giềng. LOF so local reachability mật độ của điểm với láng giềng; reachability distance dùng max(k-distance của láng giềng, khoảng cách hiện tại) để ổn định. LOF>1 biểu thị mật độ địa phương thấp hơn, nhưng ngưỡng và k quyết định sensitivity. Các vùng mật độ khác nhau làm global distance ngưỡng không phù hợp.

## Isolation Forest và One-Class SVM

Isolation Forest chia ngẫu nhiên đặc trưng và split value; điểm dễ cô lập có path ngắn. Điểm đánh giá chuẩn hóa theo chiều dài đường đi kỳ vọng trong cây ngẫu nhiên, không đo xác suất gian lận. Subsample giúp giảm chi phí và hiệu ứng masking. `contamination` chọn ngưỡng theo giả định; đặt 5% rồi thấy xấp xỉ 5% flagged không là phát hiện một tỷ lệ thật bằng dữ liệu.

One-Class SVM tìm miền bao phủ dữ liệu theo kernel, nu liên quan giới hạn tỷ lệ tập huấn luyện errors và support vectors theo điều kiện tối ưu, không đồng nhất chính xác với mọi tỷ lệ điểm ngoại lệ dự đoán. Thang đo/gamma quyết định hình dạng miền. Trong chiều cao, random projection hoặc subspace điểm ngoại lệ mining có thể hữu ích, nhưng tạo thêm cơ hội chọn mẫu tình cờ; cần giải thích được đặc trưng nào tạo bất thường.

## Đánh giá khi thiếu nhãn

LAB-OUTLIER báo số điểm flagged và Jaccard giao/hợp các tập cảnh báo. Đồng ý giữa phương pháp không chứng minh đúng vì chúng có thể cùng thiên lệch. Không có nhãn chuẩn đối chiếu thì không báo độ chính xác phân loại/F1. Có thể review một mẫu theo quy trình, đánh giá known injected anomalies có nhãn rõ là synthetic, kiểm tra ổn định ngưỡng và chi phí review. Các điểm bị gắn nhãn không được tự động xóa hoặc quy kết hành vi.

Tệp Nov2Temp có hai cột high/low nhưng thiếu timestamp và metadata đơn vị, nên không dựng câu chuyện dự báo nhiệt độ theo mùa hoặc tự gọi °C. Bản dữ liệu cố định 120 dòng chỉ dùng học cách chấm bất thường. Đối với dữ liệu bán lẻ, một đơn lớn có thể khách doanh nghiệp hợp lệ; kết luận cần chứng từ và bối cảnh nghiệp vụ.

## Bài tập có lời giải

Bài tính: Q1=10,Q3=20 thì hàng rào [-5,35]; 36 được gắn cờ, không chứng minh sai. Bài lỗi: thay nu=.05 rồi báo mô hình phát hiện chính xác 5% gian lận là sai cả về độ đo lẫn ý nghĩa nhãn. Vận dụng: so stability khi contamination=.02,.05,.1, xem các quan sát nào luôn được xếp cao và các đặc trưng giải thích, không đổi nhiều ngưỡng đến khi tạo kết luận mong muốn.

# Chuỗi, văn bản, đồ thị và dữ liệu phức tạp

## Chuỗi thời gian, dòng dữ liệu và sequential patterns

Time series có autocorrelation, trend, seasonality và thay đổi chế độ. Đặc trưng lag1 của ngày t là y(t-1); rolling mean phải shift trước để không dùng y(t). Forecast horizon quyết định dữ liệu biết: dự báo từng bước có thể dùng actual ngày trước khi ngày đó đã diễn ra; dự báo một tháng từ hôm nay không được dùng actual của các ngày tương lai làm lag. LAB-TIME công bố đây là one-step evaluation với lag thực quan sát.

Seasonal naive dự đoán bằng cùng ngày mùa trước là mô hình đối chứng mạnh và rẻ. Không bỏ mô hình đối chứng rồi xem một regression bất kỳ là tiến bộ. Ngày vắng trong dữ liệu có thể là không bán hoặc không ghi nhận; reindex rồi fill 0 là giả định, không thực tế tự có. Bài thực hành giữ missing và chỉ dùng hàng có lịch sử đủ, đồng thời nêu quần thể ngày bị giới hạn.

Dòng dữ liệu không thể luôn lưu hết, nên dùng thống kê cập nhật, reservoir lấy mẫu, sketches và cửa sổ. Welford cập nhật số đếm n, delta=x-mean_old, mean_new=mean_old+delta/n, M2_new=M2_old+delta*(x-mean_new); phương sai mẫu=M2/(n-1). Nó ổn định hơn phép trừ hai số tổng bình phương lớn trong nhiều trường hợp và cần O(1) state cho một biến. Drift cần đổi cách học hoặc cửa sổ, không chỉ cập nhật mean mãi mãi.

Sequential pattern có thứ tự. Mẫu A→B xuất hiện khi có vị trí A trước B, không nhất thiết liền nhau trừ khi định nghĩa gap yêu cầu. Giỏ {A,B} không xác định thứ tự. PrefixSpan chiếu database theo tiền tố để tăng trưởng mẫu; SPADE dùng biểu diễn vertical với thông tin vị trí; brute-force subsequences tăng mũ theo độ dài. LAB-SEQUENCE chỉ liệt kê tới độ dài3 trên chuỗi nhỏ và đếm một lần mỗi chuỗi.

## Văn bản và web

Bag-of-words bỏ thứ tự dài; n-grams giữ thứ tự cục bộ. TF-IDF gán trọng số theo tần suất trong document và độ hiếm giữa documents; công thức IDF cụ thể có làm trơn phụ thuộc thư viện. Vocabulary, min_df và IDF phải fit trong tập huấn luyện. Tokenization tiếng Việt cần xử lý từ nhiều âm tiết và dấu, khác tiếng Anh trong spam bản dữ liệu cố định. Không dùng kết quả spam tiếng Anh để khẳng định đã hiểu tiếng Việt.

Stemming cắt hình thái theo heuristic, lemmatization dùng phân tích từ vựng/ngữ pháp; stopword removal có thể làm mất phủ định quan trọng. TF-IDF + linear model là mô hình đối chứng mạnh cho nhiều bài thưa, không cần luôn dùng deep model. Text clustering theo cosine cần kiểm tra zero vector. Web content mining phân tích nội dung; structure mining phân tích links; usage mining phân tích logs và phiên truy cập. Crawl phải tuân phạm vi truy cập, không làm notebook mặc định phụ thuộc endpoint có thể ngừng hoạt động.

## Graph, recommendation và không gian

Graph có nút, edge, direction, weight và có thể nhiều loại quan hệ. Degree đếm kết nối, weighted degree tổng trọng số; PageRank còn xét cấu trúc các nút gửi link, phụ thuộc damping và xử lý dangling các nút. Betweenness dựa đường đi ngắn nên có thể khác vai trò nghiệp vụ nếu luồng thực không đi theo shortest path. Modularity communities là kết quả theo objective, không nhãn chuẩn đối chiếu.

Graph giỏ hàng trong LAB-GRAPH đặt edge weight bằng số giỏ có cả hai item. Mặt hàng phổ biến tự có degree cao, nên cần null model hoặc chuẩn hóa trước kết luận association mạnh. Gợi ý item-item dựa co-occurrence là demo, chưa được đánh giá recommendation quality. Hệ thật cần tập huấn luyện/tập kiểm tra theo thời gian hoặc user, chỉ số độ chuẩn xác@k/độ bao phủ@k/NDCG, thiếu lịch sử ở người dùng hoặc mặt hàng mới, exposure bias và diversity; không dùng RMSE ratings như thước đo duy nhất cho mọi mục tiêu.

Tọa độ latitude/longitude trên cầu cần độ đo thích hợp. Haversine dùng radian, eps cho bán kính r là r/R_Earth. DBSCAN eps=1/6371 tương ứng xấp xỉ 1km nếu R_Earth=6371km; đây là mô hình cầu gần đúng, không thay khoảng cách đường đi. Spatial autocorrelation làm split random dễ lạc quan khi lân cận tập huấn luyện/tập kiểm tra quá gần; nên xem spatial holdout nếu dùng để dự đoán vùng mới.

## Đa phương tiện, sinh học và pattern phức tạp

Ảnh là tensor không gian, âm thanh có thời gian/tần số; biểu diễn raw pixel Euclidean không bất biến góc nhìn/ánh sáng. PCA tái tạo digits trong LAB-GRAPH tối ưu tái tạo MSE, không bảo đảm giữ ngữ nghĩa tốt nhất cho mọi tác vụ. Đặc trưng extraction, transfer representation và sequence model là các mở rộng cần dữ liệu và đánh giá riêng; không có lý do khẳng định hardware speedup từ notebook CPU này.

Trong sinh học, đếm k-mer tìm motif ngắn là bước mô tả; alignment xét match/mismatch/gap và quy tắc tính điểm; gene expression clustering có số chiều lớn và batch effects. LAB-SEQUENCE dùng DNA tạo để học đếm 3-mer, không nhận kết quả sinh học hoặc lâm sàng. Dữ liệu sinh học thật cần metadata, kiểm soát batch và quyền sử dụng; không suy chức năng chỉ từ một motif xuất hiện nhiều.

## Bài tập có lời giải

Bài lỗi: `daily.rolling(7).mean()` dùng làm đặc trưng dự đoán chính daily ngày t sẽ bao gồm y(t), cần shift trước. Bài tính: 1km trên cầu R=6371 là 0.00015696 radian. Bài khái niệm: không có timestamp trong CSV thì không tự lấy thứ tự dòng làm thời gian thật. Vận dụng: trong LAB-SEQUENCE so số đếm AB có thứ tự với support {A,B}; giải thích sự khác nhau ngay cả dùng cùng các ký tự.

# Thực hành có trách nhiệm và báo cáo dự án

## Giải thích mô hình và suy luận

Permutation importance xáo một đặc trưng rồi đo giảm điểm đánh giá trên dữ liệu đánh giá; đặc trưng tương quan có thể thay nhau nên importance thấp không chứng minh biến vô ích hoặc không có tác động. Partial dependence giả định các combination đặc trưng tạo ra có ý nghĩa; khi đặc trưng phụ thuộc mạnh có thể đánh giá điểm không có trong phân phối. Local explanations giải thích prediction theo phương pháp, không biến model thành cơ chế nhân quả.

Nếu muốn biết quảng cáo làm tăng mua, cần thiết kế nhân quả như randomization hoặc các giả định nhận diện được bảo vệ. Association và predictive importance chỉ cho liên hệ. Một mô hình dự đoán rủi ro tốt có thể khai thác proxy nhạy cảm; bỏ cột nhạy cảm không tự loại mọi phân biệt. Cần xét tác động quyết định chứ không chỉ error trung bình.

## Fairness, quyền riêng tư và drift

Demographic parity so selection rate, equalized odds so TPR/FPR giữa nhóm, calibration so ý nghĩa xác suất. Các tiêu chí có thể xung đột khi tỷ lệ nền khác nhau; không có một độ đo duy nhất thay quyết định chính sách. LAB-RESP dùng ví dụ tạo tám điểm để tính rõ từng mẫu số. Không gán nhóm nhạy cảm giả lên wine rồi viết như kết quả công bằng xã hội thật.

Ẩn tên không chắc đã ẩn danh: tổ hợp địa lý, tuổi và thời gian có thể tái nhận diện. Chỉ xuất phần dữ liệu cần cho học, không đăng khóa API hoặc thông tin riêng. Ghi nguồn và giấy phép; dữ liệu trong repository công khai không tự có thông tin nguồn gốc hoàn hảo. Các tệp PDF sách/slide gốc không thuộc gói phát hành GitHub của tài liệu tự biên soạn.

Data drift là thay phân phối đặc trưng, label shift thay phân phối nhãn, concept drift thay quan hệ y|X; các dạng có thể đồng thời và khó phân biệt khi nhãn đến muộn. KS statistic so hai phân phối một chiều; p-value nhạy kích thước mẫu, nhiều phép thử cần kiểm soát. Drift đặc trưng không đồng nhất lỗi model tăng; performance monitoring cần nhãn đúng và theo thời gian. Trigger retraining phải đi cùng đánh giá và khả năng rollback, không tập huấn luyện tự động chỉ vì một p-value nhỏ.

## Báo cáo dự án có thể kiểm tra

Báo cáo nên mở bằng câu hỏi, phạm vi và kết quả có điều kiện; sau đó dữ liệu, nhãn, split, pipeline, mô hình đối chứng, độ đo, kết quả, phân tích lỗi, giới hạn và bước kiểm chứng tiếp. Lưu commit, seed, phiên bản và data manifest. Một bảng kết quả phải nói n tập huấn luyện/tập kiểm tra, đơn vị độ đo, cách chọn model và dữ liệu nào bị loại. Không đưa độ chính xác nhiều chữ số như độ chắc chắn khoa học nếu mẫu nhỏ.

Khi làm nhóm, phân công theo artifact và dùng chung hợp đồng dữ liệu/nhãn/split; tránh mỗi thành viên đổi seed để tìm số đẹp rồi gộp bảng. Code review kiểm tra rò rỉ thông tin và logic quan trọng trước tối ưu style. README phải đủ để người khác Run all và build PDF mà không dựa lời nhắc trong chat. Bằng chứng thực thi không thay kiểm tra nội dung: một notebook chạy không exception vẫn có thể tính sai độ đo hoặc chọn sai quần thể.

## Bài tập dự án và hướng dẫn chấm

Chọn một bài toán từ dữ liệu sẵn có; dành 2 điểm cho câu hỏi/đơn vị/thời điểm; 2 cho kiểm toán và pipeline; 2 cho mô hình đối chứng/split/lựa chọn siêu tham số; 2 cho độ đo/phân tích lỗi; 2 cho giải thích, giới hạn và tái lập. Không cộng điểm chỉ vì dùng thuật toán phức tạp. Lời giải không là một điểm đánh giá cố định: đáp án tốt phải bảo vệ được mỗi quyết định và cho người khác chạy lại; nếu dữ liệu không đủ trả lời câu hỏi, kết luận giới hạn có thể là kết quả đúng.
