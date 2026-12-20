# Bài ôn tập và lời giải theo hình thức đánh giá

Các câu dưới đây tự biên soạn để kiểm tra khả năng phân biệt khái niệm và lập luận. Chúng không phải dự đoán đề thi. Câu trắc nghiệm có một đáp án đúng; phần tự luận trình bày liên tục từ dữ kiện, công thức và phép tính đến kết luận.

## Trắc nghiệm: câu hỏi, đáp án và từng phương án

**Câu 1.** Đặc trưng nào phù hợp để dự báo đơn có bị hủy ngay lúc khách đặt đơn?

- **A.** Ngày hoàn tiền của đơn.
- **B.** Tổng giá trị giỏ đã biết lúc đặt đơn.
- **C.** Lý do hủy được nhập sau khi hủy.
- **D.** Số cuộc gọi khiếu nại sau giao hàng.

**Đáp án B.** Giá trị giỏ đã tồn tại tại thời điểm dự báo. A và C xuất hiện sau kết quả hủy nên làm lộ nhãn; D cũng dùng thông tin tương lai. Một cột có trong tệp lịch sử chưa đủ điều kiện để dùng cho dự báo tại thời điểm sớm hơn.

**Câu 2.** Khi roll-up doanh thu trung bình của hai cửa hàng có số giao dịch khác nhau, cần lưu gì để tính chính xác?

- **A.** Chỉ trung bình mỗi cửa hàng.
- **B.** Chỉ trung vị.
- **C.** Tổng doanh thu và số giao dịch.
- **D.** Chỉ doanh thu lớn nhất.

**Đáp án C.** Trung bình chung bằng tổng các tổng doanh thu chia tổng số giao dịch. A làm mất trọng số khi hai nhóm khác cỡ; B và D không đủ thông tin để khôi phục trung bình. AVG là độ đo đại số nhờ các thành phần SUM và COUNT.

**Câu 3.** Với Apriori, nếu tập AB không đủ support thì kết luận nào đúng ở cùng ngưỡng?

- **A.** Mọi tập chứa AB đều không đủ support.
- **B.** Mọi tập con của AB đều không đủ support.
- **C.** Luật A→B chắc chắn có confidence thấp.
- **D.** A và B độc lập.

**Đáp án A.** Một giao dịch chứa tập lớn hơn AB cũng phải chứa AB nên số đếm không tăng. B đảo sai chiều tính chất; C không suy được vì confidence còn phụ thuộc số đếm A; D không được xác định chỉ từ việc vượt hay không vượt một ngưỡng support.

**Câu 4.** Hai lần PCA cho vector thành phần chính trái dấu nhau nhưng điểm chiếu cũng đổi dấu tương ứng. Nhận định nào đúng?

- **A.** Lần sau chắc chắn sai.
- **B.** Phải giữ dấu dương của mọi hệ số.
- **C.** Hai lần dùng số thành phần khác nhau.
- **D.** Không gian chiếu và tái tạo có thể hoàn toàn giống nhau.

**Đáp án D.** Thay v bằng -v và z bằng -z giữ tích zv không đổi. A và B bỏ qua tính không duy nhất của dấu vector riêng; C không suy ra từ dấu. Kiểm tra nên dựa trên không gian chiếu, phương sai và phép tái tạo.

**Câu 5.** Mô hình luôn đoán âm trên 1.000 mẫu có 10 dương cho kết quả nào?

- **A.** Recall 99%.
- **B.** Accuracy 99%, recall 0.
- **C.** F1 99%.
- **D.** Precision chắc chắn bằng 1.

**Đáp án B.** Có 990 TN và 10 FN, không có TP nên accuracy=0.99 và recall=0. A nhầm tỷ lệ phân loại đúng với tỷ lệ phát hiện dương; C sai vì không có TP; D sai vì không có dự đoán dương, mẫu số precision bằng 0 và cần quy ước báo cáo.

**Câu 6.** Trong DBSCAN với lân cận tính cả chính điểm xét, một điểm không lõi nhưng thuộc lân cận của điểm lõi là gì?

- **A.** Luôn là nhiễu.
- **B.** Tâm cụm.
- **C.** Điểm biên.
- **D.** Support vector.

**Đáp án C.** Đây là định nghĩa điểm biên. A sai vì điểm có thể được gán vào cụm; B là khái niệm đại diện trong phương pháp khác, DBSCAN không cần một tâm; D thuộc SVM. Min_samples phải được hiểu nhất quán với quy tắc đếm lân cận của bài.

**Câu 7.** Responsibility trong GMM biểu thị gì?

- **A.** Xác suất hậu nghiệm thuộc thành phần theo mô hình.
- **B.** Mức giảm SSE khi gộp hai cụm.
- **C.** Khoảng cách tới tâm gần nhất.
- **D.** Xác suất đã được xác nhận về một phân khúc kinh doanh thật.

**Đáp án A.** Responsibility được tính từ tiên nghiệm thành phần và mật độ theo Bayes. B là tiêu chí liên quan Ward; C có thể giúp tạo responsibility nhưng không phải chính đại lượng đó; D vượt quá ý nghĩa của mô hình, vì thành phần Gaussian chưa tự trở thành nhãn kinh doanh đã kiểm chứng.

**Câu 8.** Fit TF-IDF trên cả train và test rồi chỉ fit bộ phân loại trên train gây vấn đề nào?

- **A.** Không có vấn đề vì TF-IDF không dùng y.
- **B.** Chỉ làm code chậm.
- **C.** Làm mọi từ có IDF bằng 1.
- **D.** Vocabulary và IDF đã nhìn phân phối test, tạo rò rỉ thông tin.

**Đáp án D.** Các tham số biểu diễn cũng phải được học trong train. A sai vì rò rỉ không nhất thiết dùng nhãn; B bỏ qua ảnh hưởng đến đánh giá; C không đúng công thức IDF. Pipeline phải chứa cả vectorizer và classifier khi CV.

## Tự luận 1: khai phá luật có đủ bước

**Đề bài.** Có sáu giỏ AB, AB, AC, BC, ABC, C. Dùng ngưỡng support 1/3 và confidence 0.7. Tìm các tập thường xuyên bằng Apriori; tính support, confidence và lift của A→B; nêu ý nghĩa.

**Lời giải.** Số giao dịch là n=6 nên ngưỡng đếm bằng $\lceil6/3\rceil=2$. Đếm mức một cho A=4, B=4, C=4, vì vậy cả ba tập đơn đều phổ biến. Nối chúng tạo C2 gồm AB, AC, BC; các số đếm lần lượt là 3,2,2 nên L2 chứa đủ ba cặp. Ứng viên ABC có mọi tập con hai mục trong L2 nên chưa bị tỉa ở bước kiểm tra tập con. Tuy nhiên ABC chỉ xuất hiện một giỏ, dưới ngưỡng đếm 2, nên L3 rỗng và thuật toán dừng.

Với luật A→B, $s(AB)=3/6=1/2$, $s(A)=s(B)=4/6=2/3$. Do đó confidence bằng $(1/2)/(2/3)=3/4=0.75$, vượt ngưỡng 0.7; lift bằng $(3/4)/(2/3)=9/8=1.125$. Luật đạt cả hai ngưỡng. Trong mẫu này, 75% giỏ có A cũng có B, cao hơn tỷ lệ B chung là khoảng 66.67%; lift diễn đạt mức cao hơn tương đối 12.5% so tỷ lệ nền. Nó không cho biết doanh thu sẽ tăng 12.5%, cũng không chứng minh mua A gây ra mua B. Với sáu giỏ, cần kiểm chứng trên dữ liệu đủ lớn trước ứng dụng.

## Tự luận 2: chọn phép chia cây và đánh giá đúng phạm vi

**Đề bài.** Một nút có sáu mẫu gồm bốn dương, hai âm. Phép chia tạo nút trái gồm ba dương, nút phải gồm một dương và hai âm. Tính entropy, information gain, mức giảm Gini và giải thích liệu phép chia này đủ để khẳng định mô hình dự báo tốt hay chưa.

**Lời giải.** Entropy ở nút cha là $H_0=-(4/6)\log_2(4/6)-(2/6)\log_2(2/6)\approx0.918296$ bit. Nút trái thuần nên entropy bằng 0. Nút phải có tỷ lệ (1/3,2/3) nên entropy bằng 0.918296 bit. Mỗi nút có ba mẫu, do đó entropy sau chia là $(3/6)0+(3/6)0.918296=0.459148$. Information gain bằng $0.918296-0.459148=0.459148$ bit.

Gini cha là $1-(2/3)^2-(1/3)^2=4/9$. Gini trái bằng 0 và Gini phải bằng 4/9, nên Gini có trọng số sau chia bằng 2/9. Mức giảm Gini vì vậy bằng 2/9≈0.222222. Cả hai tiêu chí đều cho thấy phép chia làm lớp thuần hơn trên sáu mẫu tại nút.

Kết quả này chỉ đánh giá độ cải thiện cục bộ trên dữ liệu đang dùng xây cây. Muốn khẳng định chất lượng dự báo cần kiểm tra xem thuộc tính chia có sẵn lúc dự báo, có làm lộ nhãn hay chỉ ghi nhớ ID không; sau đó chọn độ sâu/pruning trên tập thẩm định và đánh giá pipeline trên dữ liệu chưa dùng lựa chọn. Mức giảm impurity dương chưa đủ thay thế các bước đó.

## Tự luận 3: sửa một quy trình dự báo có rò rỉ

**Đề bài.** Nhóm nghiên cứu dự báo giá nhà. Họ tạo price_per_area từ giá giao dịch, điền thiếu và scale trên toàn bảng, chia random các lần bán của cùng căn, thử nhiều mô hình rồi chọn mô hình có MAE test nhỏ nhất. Hãy phân tích và viết lại thiết kế phù hợp cho mục tiêu dự báo giao dịch tương lai.

**Lời giải.** Biến price_per_area chứa trực tiếp mục tiêu price nên không có sẵn khi cần dự báo giá chưa biết; phải loại khỏi bộ đặc trưng. Điền thiếu và chuẩn hóa toàn bảng làm tham số xử lý nhìn phân phối của tập kiểm tra. Chia random còn cho phép lịch sử và tương lai của cùng căn nằm ở cả hai phía, trong khi câu hỏi nghiên cứu là dự báo giao dịch về sau. Cuối cùng, dùng MAE test để chọn mô hình biến test thành tập thẩm định và làm kết quả báo cáo lạc quan.

Thiết kế mới bắt đầu bằng đơn vị quan sát là một giao dịch và ngày dự báo cụ thể. Chỉ dùng thuộc tính cùng lịch sử đã biết trước ngày đó. Sắp theo thời gian và giữ một giai đoạn cuối làm test. Nếu mục tiêu bổ sung là dự báo căn chưa từng thấy, phải thiết kế tách nhóm mã căn hoặc báo riêng chất lượng trên nhóm này; nếu cho phép dùng lịch sử cùng căn, chỉ sử dụng quá khứ đã được quan sát và công bố điều kiện đó. Không tự xóa giao dịch lặp nếu điều này làm đổi quần thể mà không giải thích.

Trên phần train, tạo pipeline điền thiếu, mã hóa, scale khi mô hình cần và estimator; dùng các phần thẩm định tiến về phía trước để chọn siêu tham số theo MAE. So với baseline trung vị học từ train, rồi fit cấu hình được chọn trên toàn train. Test cuối chỉ dùng để đánh giá một quy trình đã cố định, đồng thời báo MAE, RMSE, cỡ mẫu, đơn vị tiền và lỗi theo nhóm giá/vùng. Kết luận phải giới hạn ở giai đoạn, khu vực và loại giao dịch có dữ liệu; dữ liệu nhà đã bán chưa tự đại diện toàn bộ nhà trên thị trường.
