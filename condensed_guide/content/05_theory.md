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

Các phép biến đổi được học trong từng vòng kiểm định chéo. Một bước “không dùng y” như PCA vẫn có thể rò rỉ thông tin nếu fit trên tập kiểm tra vì nó đã nhìn phân phối tập kiểm tra. Ngược lại, kiểm tra schema và quy tắc parse không học từ dữ liệu có thể áp trước split. Phân biệt rõ kiểm toán đầu vào với học tham số; pipeline giúp thực thi kỷ luật này [@sklearn].

## Lựa chọn đặc trưng, PCA và SVD

Phương pháp lọc (filter) chọn theo thống kê như phương sai, thông tin tương hỗ hoặc chi-square. Phương pháp bao (wrapper) tìm tập con bằng hiệu quả dự đoán của mô hình; phương pháp nhúng (embedded) lựa chọn ngay trong quá trình tối ưu, như Lasso tạo một số hệ số bằng 0. Phép chọn đặc trưng chi-square của thư viện thường yêu cầu giá trị không âm, không áp lên z-score âm rồi bỏ qua cảnh báo. Chọn tập con trên toàn dữ liệu trước khi CV cũng gây rò rỉ; bước chọn phải nằm trong từng vòng huấn luyện của CV.

PCA giải $\max_{\|v\|=1}v^TSv$. Lagrange cho $Sv=\lambda v$, nên hướng tối đa là vector riêng lớn nhất. Các hướng tiếp theo vuông góc với các hướng đã chọn và giữ lại nhiều phương sai nhất trong phần còn lại. Với dữ liệu centered, chiếu $Z=XV_k$, tái tạo $\hat X=ZV_k^T$, sai số bình phương nhỏ nhất trong các xấp xỉ hạng k. Chuẩn hóa trước PCA tùy mục tiêu: giữ phương sai theo đơn vị thật hoặc so biến trên cùng thang đo.

Ví dụ ba điểm (1,1),(2,2),(3,3), tâm=(2,2), hiệp phương sai=[[1,1],[1,1]]. Trị riêng 2 và 0, hướng chính $(1,1)/\sqrt2$. Tọa độ chiếu là $(-\sqrt2,0,\sqrt2)$, giữ một thành phần tái tạo chính xác. Hướng $(-1,-1)/\sqrt2$ cũng đúng với điểm chiếu đổi dấu. LAB-PCA kiểm tra trị riêng bằng cả SVD và sklearn trên wine.

TruncatedSVD thường dùng cho ma trận TF-IDF thưa mà không trừ trung bình, vì phép trừ này có thể biến phần lớn số 0 thành số khác 0. Mục tiêu do đó khác PCA trên dữ liệu đã tâm hóa. Lấy mẫu, tổng hợp, histogram, biến đổi wavelet và mô hình tham số là những cách giảm dữ liệu khác. Biến đổi Haar trên cặp (a,b) dùng trung bình/hiệu chuẩn hóa $(a+b)/\sqrt2,(a-b)/\sqrt2$; bỏ hệ số nhỏ tạo xấp xỉ có mất thông tin. Không phải mọi phép nén đều bảo toàn cấu trúc có ích cho khai phá.
