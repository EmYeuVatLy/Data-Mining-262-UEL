# Phân cụm từ phân hoạch đến mật độ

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
