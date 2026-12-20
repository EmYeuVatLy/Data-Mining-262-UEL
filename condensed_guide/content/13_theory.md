# Phân cụm nâng cao: mô hình, lưới và ràng buộc

## GMM và thuật toán EM

GMM giả $p(x)=\sum_{k=1}^K\pi_k\mathcal N(x\mid\mu_k,\Sigma_k)$, với pi không âm tổng 1. Một điểm có xác suất hậu nghiệm responsibility cho mọi component, không chỉ nhãn cứng. E-step tính $r_{ik}=\pi_kN(x_i\mid\mu_k,\Sigma_k)/\sum_l\pi_lN(x_i\mid\mu_l,\Sigma_l)$. M-step cập nhật $N_k=\sum_i r_{ik}$, $\pi_k=N_k/n$, $\mu_k=\sum_i r_{ik}x_i/N_k$, hiệp phương sai là trung bình có trọng số quanh mean mới.

EM không giảm hàm hợp lý trong điều kiện cập nhật chính xác, nhưng có nghiệm tối ưu cục bộ và hiệp phương sai suy biến nếu component ôm một điểm. Điều chuẩn hiệp phương sai, nhiều khởi tạo và kiểm tra sự hội tụ cần thiết. AIC=2p-2logL, BIC=p log n-2logL cân bằng độ khớp với số tham số dưới giả định mô hình; chọn BIC thấp không chứng minh số phân khúc thật. LAB-ADVANCED tính một bước EM đối xứng trên (-2,-1,1,2); LAB-CLUSTER fit GMM nhiều K và báo BIC/AIC.

Fuzzy c-means tối thiểu $\sum_{ik}u_{ik}^{m}\|x_i-c_k\|^2$ với m>1, tổng membership mỗi dòng=1. Membership cập nhật theo tỷ lệ khoảng cách, tâm là trung bình trọng số u^m. m gần1 thiên cứng, m lớn làm membership đều hơn. Membership fuzzy không tự là xác suất sinh dữ liệu; không dùng thay xác suất hậu nghiệm GMM khi tính risk kỳ vọng nếu không có lý do.

## STING, CLIQUE và subspace

STING chia không gian thành ô phân cấp, lưu số đếm và thống kê từng ô, lọc từ cấp thô tới mịn theo điều kiện truy vấn/mật độ. Ranh giới cụm bám cấu trúc ô và phụ thuộc độ phân giải. CLIQUE rời rạc từng chiều, tìm các ô có mật độ đủ cao trong subspaces bằng Apriori theo chiều, nối ô có mật độ đủ cao kề nhau rồi tạo mô tả gọn. Mọi projection của một ô có mật độ đủ cao trong không gian nhiều chiều có số đếm không nhỏ hơn nên có thể prune ứng viên.

LAB-GRID minh họa nối ô dày 2D; nó không có toàn bộ subspace enumeration/minimal description của CLIQUE và không lưu thống kê nhiều cấp của STING. Việc phân biệt này quan trọng: một plot ô màu không đủ chứng minh đã cài hai thuật toán gốc. Người học có thể bổ sung thí nghiệm sau khi hiểu ba bước khác nhau: discretize, chọn ô có mật độ đủ cao, nối và mô tả.

Subspace clustering tìm các cụm trong các tập chiều khác nhau; projected clustering gán subspace đặc trưng cho từng cụm; biclustering tìm nhóm hàng/cột đồng thời. Một global PCA không tương đương cả ba. PROCLUS dùng medoid và chiều liên quan theo cụm; CLIQUE dùng grid và mật độ trong các subspace. Nhiều tổ hợp chiều tạo kiểm định nhiều giả thuyết và chi phí mũ, cần giới hạn và tiêu chí ổn định.

## Ràng buộc và đồ thị

Must-link bắc cầu tạo component: A phải cùng B, B cùng C thì A cùng C. Cannot-link không bắc cầu. Nếu một cannot-link nằm trong cùng must-link component, hệ vô nghiệm. COP-KMeans gán từng điểm vào cụm gần nhất thỏa constraints và có thể thất bại nếu không có gán hợp lệ theo thứ tự, khác chứng minh không có nghiệm toàn cục. LAB-GRID liệt kê gán của ít component để có nghiệm chính xác mẫu nhỏ, chi phí $k^m$ nên không áp quy mô lớn.

Ràng buộc không gian như vật cản làm khoảng cách đường đi khác Euclidean; phải mô hình hóa graph đường đi hoặc khoảng cách tránh vật cản. Không ghép hai bờ sông chỉ vì tọa độ gần nếu tuyến vận chuyển không qua được. Graph clustering lại quan tâm connectivity, cut hoặc modularity. Modularity so số cạnh trong cộng đồng với null model, có resolution limit và phụ thuộc thuật toán; một community không tự là nhóm xã hội có ý nghĩa đã được xác nhận.
