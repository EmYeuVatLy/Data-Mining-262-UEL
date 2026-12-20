# Hiểu dữ liệu, thống kê và phụ thuộc

## Thang đo quyết định phép tính có nghĩa

Thang định danh (nominal) chỉ phân biệt các nhóm, như mã vùng. Thang thứ bậc (ordinal) có thứ tự nhưng chưa định lượng khoảng cách, như hài lòng thấp/vừa/cao. Thang khoảng (interval) có khoảng chênh lệch bằng nhau nhưng mốc 0 quy ước; thang tỷ lệ (ratio) có mốc 0 thực và phép so tỷ số có ý nghĩa. Đọc mã bưu chính thành số nguyên không làm nó thành đại lượng liên tục; mã lớp 0,1,2 cũng không có nghĩa khoảng cách lớp 0–2 gấp đôi khoảng cách 0–1.

Phân loại theo cấu trúc khác thang đo: cross-section là nhiều đối tượng trong một lát; time series là chuỗi một đối tượng qua thời gian; panel là nhiều đối tượng lặp. Nguồn sơ cấp/thứ cấp nói cách thu thập, không quyết định dữ liệu sạch hay đáng tin. Cần kiểm toán coverage, đơn vị, khung lấy mẫu, cơ chế thiếu dữ liệu và thời điểm cập nhật.

## Thống kê mô tả và trực quan hóa

Trung bình, trung vị và mốt là ba khái niệm khác nhau. Dữ liệu nhiều mốt có thể biểu thị hỗn hợp nhóm. Quantile phụ thuộc quy tắc nội suy; do đó khi tính IQR từ mẫu nhỏ cần thống nhất phương pháp. Histogram nhạy bề rộng bin, mật độ không phải xác suất tại một điểm; boxplot nén thông tin nhưng che cấu trúc nhiều mốt. Scatter cần alpha hoặc lấy mẫu khi chồng điểm; log thang đo thay đổi cách đọc khoảng cách.

Pearson đo liên hệ tuyến tính: $r=\sum_i(x_i-\bar x)(y_i-\bar y)/\sqrt{\sum_i(x_i-\bar x)^2\sum_i(y_i-\bar y)^2}$. Tính hệ số không đòi phân phối chuẩn; các kiểm định và khoảng tin cậy cổ điển có giả định bổ sung. $r=0$ không loại quan hệ phi tuyến: với X đối xứng quanh 0 và Y=X², tương quan có thể bằng 0 dù Y được xác định hoàn toàn bởi X.

Spearman là Pearson của hạng. Công thức $1-6\sum_i d_i^2/[n(n^2-1)]$ áp trực tiếp khi không có hạng trùng; có ties phải dùng average ranks và tương quan hoặc hiệu chỉnh đúng. Ngưỡng “0.8 mạnh” trong slide là quy ước minh họa, không quy luật mọi lĩnh vực. Tương quan cao không chứng minh hai đặc trưng tương đương hoặc một biến gây biến kia.

Nghịch lý Simpson trong LAB-DIST: nhóm A có 81/87 thành công ở nhóm easy và 192/263 ở hard; B là 234/270 và 55/80. A tốt hơn trong từng nhóm, nhưng gộp A=273/350 còn B=289/350. Tỷ trọng nhóm thay đổi làm đảo kết luận. Không tự chọn cách phân tầng theo kết quả muốn có; cần mô hình nguyên nhân và thiết kế nghiên cứu phù hợp.

## Khoảng cách và độ tương đồng

Với $p\ge 1$, khoảng cách Minkowski: $d_p(x,y)=(\sum_j|x_j-y_j|^p)^{1/p}$, p=1 là Manhattan, p=2 Euclidean, p tiến vô cùng là Chebyshev. Biến tiền có độ lớn hàng trăm nghìn có thể lấn át biến số phòng chỉ có vài đơn vị trong phép tính khoảng cách. Khoảng cách Mahalanobis dùng hiệp phương sai nghịch đảo để xét hướng và tương quan, nhưng hiệp phương sai kém điều kiện hoặc d lớn hơn n làm ước lượng khó; cần điều chuẩn.

Cosine là $x^Ty/(\|x\|\|y\|)$, hữu ích cho văn bản thưa khi hướng quan trọng hơn độ dài. Không định nghĩa cho vector 0 nếu chưa có quy ước. Jaccard của hai tập là giao/hợp và bỏ đồng vắng mặt; với giỏ hàng, hai người đều không mua hàng nghìn món không nên tự động coi rất giống nhau. Simple matching lại coi 0-0 có thông tin, phù hợp ngữ cảnh khác.

Gower gộp các khoảng cách từng thuộc tính sau chuẩn hóa theo khoảng biến thiên hoặc mức phân loại, dùng trọng số chỉ trên thuộc tính có quan sát. Ví dụ tuổi 20 và 40 với khoảng biến thiên 40 cho khoảng cách 0.5; vùng khác nhau cho 1; trung bình là 0.75. Ordinal cần ánh xạ thứ hạng và thang đo có giải thích, không coi mọi mức cách đều nếu không chấp nhận giả định đó. Khi khoảng biến thiên=0, cột không đóng góp hoặc được xử lý riêng.

Lời nguyền số chiều có nhiều mặt: thể tích không gian tăng, dữ liệu thưa, láng giềng khó xác định, khoảng cách gần/xa có thể tập trung. Thêm các cột nhiễu có thể phá silhouette ngay khi cấu trúc 2D không đổi. Giảm chiều phải dựa vào mục tiêu; PCA giữ phương sai không bảo đảm giữ thông tin phân loại ít phương sai.

## Entropy, cross-entropy và KL

Self-information của một kết quả có xác suất p là $-\log_2 p$; entropy là kỳ vọng của self-information, $H(P)=-\sum_i p_i\log_2p_i$. Một sự kiện hiếm có self-information cao, nhưng không có nghĩa một phân phối hầu như luôn cho cùng kết quả có entropy cao. Entropy cực đại bằng log₂m với m kết quả đồng xác suất. Dùng quy ước $0\log 0=0$.

Cross-entropy $H(P,Q)=-\sum_i p_i\log q_i$ đo chi phí kỳ vọng khi P là phân phối đúng còn Q dùng để mã hóa/mô hình hóa. $D_{KL}(P\|Q)=\sum_i p_i\log(p_i/q_i)=H(P,Q)-H(P)$, không đối xứng và không thỏa bất đẳng thức tam giác. Nếu p>0 nhưng q=0, KL vô hạn. KL là độ phân kỳ, không phải một metric khoảng cách.

Cho P=(0.5,0.5), Q=(0.9,0.1), H(P)=1 bit, cross-entropy khoảng 1.737 và KL khoảng 0.737 bit. Đảo P,Q cho kết quả khác. Entropy thị phần mô tả độ phân tán, nhưng entropy cao không tự chứng minh cạnh tranh hoàn hảo; cấu trúc ngành, rào cản và hành vi cần bằng chứng khác. KL ước lượng từ histogram nhạy bin và làm trơn.

## Copula và phụ thuộc đuôi

Theo biểu diễn Sklar, $F_{XY}(x,y)=C(F_X(x),F_Y(y))$. Với biên liên tục, copula xác định duy nhất trên miền liên quan. Với biên rời rạc, tính duy nhất không còn theo cùng nghĩa. Khi có mật độ đủ trơn: $f_{XY}=f_X f_Y c(F_X,F_Y)$; công thức mật độ này không áp máy móc cho biến rời rạc. Copula mô tả phụ thuộc, không thay thế ước lượng biên hoặc thẩm định dữ liệu.

Gaussian copula là $C_\rho(u,v)=\Phi_\rho(\Phi^{-1}(u),\Phi^{-1}(v))$. Với $|\rho|<1$, hệ số phụ thuộc đuôi tiệm cận bằng 0, nhưng đồng xuất hiện cực trị ở ngưỡng hữu hạn vẫn có thể lớn. Clayton với theta>0: $C=(u^{-\theta}+v^{-\theta}-1)^{-1/\theta}$, phụ thuộc đuôi dưới $\lambda_L=2^{-1/\theta}$ và đuôi trên 0. Gumbel với theta≥1: $C=\exp\{-[( -\log u)^\theta+(-\log v)^\theta]^{1/\theta}\}$, đuôi trên $\lambda_U=2-2^{1/\theta}$ và đuôi dưới 0, trừ các giới hạn suy biến cần xét riêng.

Tại theta=1, Gumbel là độc lập vì $\exp(\log u+\log v)=uv$. Với theta=2, Clayton có lambda dưới khoảng 0.7071 còn Gumbel có lambda trên khoảng 0.5858. LAB-COPULA mô phỏng Gaussian copula và đổi biên sang lognormal/exponential. Giữ cùng copula không giữ Pearson giữa biến gốc; phụ thuộc thứ hạng là góc nhìn khác. Chọn họ copula phải dựa dữ liệu và kiểm tra độ phù hợp, không chỉ vì câu chuyện “sụp đổ cùng nhau”.
