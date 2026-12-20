# Bản đồ ôn tập, thuật ngữ và đối chiếu nguồn

## Chọn phương pháp từ câu hỏi

|Mục tiêu|Điểm khởi đầu|Nội dung cần đọc cùng|
|---|---|---|
|Mô tả nhóm và tổng hợp|Thống kê, AOI, SQL/OLAP|Đơn vị quan sát, mẫu số, grain và tính cộng được|
|Tìm mặt hàng đi cùng|Apriori, FP-growth, Eclat|Support, confidence, lift; kiểm chứng luật và quy mô đầu ra|
|Dự đoán nhãn bảng|Dummy, logistic, cây, forest|Nguồn nhãn, thời điểm đặc trưng, CV và chi phí lỗi|
|Phân loại văn bản|TF-IDF với NB/mô hình tuyến tính|Tách từ, trùng văn bản, từ vựng và hiệu chuẩn|
|Dự đoán số|Baseline hằng, OLS/Ridge, cây|Đơn vị y, phần dư, điều chuẩn và ngoại suy|
|Nhóm cụm gọn|k-means/k-medoids|Chuẩn hóa, k, khởi tạo và độ ổn định|
|Nhóm theo kết nối/mật độ|Phân cấp, DBSCAN/OPTICS|Linkage, eps, nhiễu và mật độ khác nhau|
|Nhóm mềm hoặc không gian con|GMM, fuzzy, CLIQUE|Giả định phân phối, membership, độ phân giải và số chiều|
|Cảnh báo khác thường|IQR, LOF, Isolation Forest|Bối cảnh, ngưỡng, nhãn xác minh và chi phí kiểm tra|
|Dữ liệu có thứ tự|Lag/baseline thời gian, PrefixSpan|Horizon, gap, ngày thiếu và rò rỉ tương lai|

Không có phương pháp tốt nhất độc lập với dữ liệu và tiêu chí. Hãy chọn baseline đủ đơn giản để phát hiện lỗi thiết kế, rồi chỉ tăng độ phức tạp khi có bằng chứng thẩm định phù hợp.

## Thuật ngữ cần dùng nhất quán

**Parameter** là tham số học được khi fit, chẳng hạn hệ số hồi quy; **hyperparameter** là siêu tham số do quy trình lựa chọn quyết định, chẳng hạn độ sâu cây. **Fit** học trạng thái từ dữ liệu; **transform** áp dụng phép đổi biểu diễn đã xác định; **predict** trả dự đoán. Một thao tác không dùng nhãn vẫn có thể làm lộ thông tin nếu học từ test.

**Accuracy** là tỷ lệ phân loại đúng toàn bộ; **precision** là tỷ lệ dương thật trong các dự đoán dương; **recall/sensitivity** là tỷ lệ phát hiện trong các dương thật. **Coverage** của một luật là lượng đối tượng thỏa điều kiện, phải chỉ rõ dùng số đếm hay tỷ lệ. **Support** trong luật kết hợp là tỷ lệ/số giỏ chứa tập mục; `support` trong báo cáo phân loại lại là số mẫu nhãn thật. **Confidence** của luật là tỷ lệ có điều kiện thực nghiệm, khác khoảng tin cậy thống kê.

**Centroid** là tâm trung bình; **medoid** là một quan sát đại diện; **component** là thành phần của mô hình hỗn hợp. **Responsibility** có ý nghĩa xác suất hậu nghiệm trong GMM; **fuzzy membership** là mức thuộc theo mục tiêu fuzzy. **Noise** của DBSCAN là nhãn chưa được gán vào cụm theo tham số đã chọn, không tự đồng nghĩa dữ liệu sai.

**Discrimination** khi đánh giá mô hình chỉ khả năng phân biệt/xếp hạng; khi so sánh lớp trong khai phá mô tả lại chỉ việc tìm đặc trưng khác nhau giữa lớp. **Calibration** là độ phù hợp giữa xác suất dự báo và tần suất quan sát. **Data drift** nói về biến đổi phân phối; **causality** là quan hệ nhân quả và đòi thiết kế/giả định nhận diện riêng.

## Cách đối chiếu với bản đầy đủ và notebook

Bản này giữ 35 nhóm nội dung tổng quát của tài liệu 109 trang và bổ sung các mục thiếu sau khi đối chiếu trực tiếp với slide/giáo trình. Những phần được dẫn sang bản đầy đủ hoặc notebook là mã của 33 LAB, các bảng/hình thực nghiệm dài và ba đề thi mẫu cũ. Các bài tính trong bản này được chọn để đọc độc lập; Chương 18 có thêm bộ câu hỏi và lời giải theo hình thức đánh giá.

Các phương pháp lịch sử như MultiWay, Star-Cubing, CHAMELEON, STING, CLIQUE, CBA, CMAR và CPAR được trình bày về mục tiêu, cơ chế và giới hạn. Mức bao phủ này không có nghĩa notebook đã cài mọi thuật toán gốc. Khi cần mã đầy đủ, tìm LAB theo `coverage.csv` và chạy notebook tổng hợp; khi cần chứng minh hoặc chi tiết của biến thể, đọc tiếp đúng chương trong sách nguồn.

Bảng sau dùng số chương của bản này. S01 là slide giới thiệu bổ sung; S02 là đề cương; S03–S07 là các slide Chương 1–5; S08 là sách Han, Kamber và Pei. Các vị trí trang là **trang PDF**, giữ cùng quy ước với bản đầy đủ. Dòng nguồn có nhiều khoảng trang được giữ nguyên trong tệp CSV đi kèm.
