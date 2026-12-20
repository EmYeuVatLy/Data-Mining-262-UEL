# Hồi quy và dự báo

## Mô hình, giả định và ý nghĩa của hệ số

Hồi quy dự đoán đại lượng số. Với mô hình tuyến tính $\hat y_i=b+\sum_jw_jx_{ij}$, phương pháp bình phương tối thiểu cực tiểu hóa tổng bình phương phần dư. Tuyến tính nghĩa là tuyến tính theo tham số; có thể dùng x² hoặc spline làm đặc trưng mà vẫn tuyến tính theo hệ số. Đa thức không tự trở thành một mô hình kinh tế phù hợp; ngoại suy ngoài miền quan sát có thể tăng nhanh vô lý.

Để dự đoán, giả định quan trọng là quan hệ đủ ổn định giữa tập huấn luyện và môi trường dùng. Để suy luận hệ số bằng công thức cổ điển, cần thêm điều kiện về ngoại sinh, cấu trúc sai số, rank và cách lấy mẫu. Phương sai sai số thay đổi không làm tự động mọi dự đoán vô dụng, nhưng làm sai sai số chuẩn theo công thức cổ điển và ảnh hưởng hiệu quả. Phần dư không có trung bình 0 trên tập kiểm tra có thể chỉ drift hoặc mô hình thiếu hệ số chặn, không được kết luận một nguyên nhân duy nhất.

Đa cộng tuyến làm hệ số không ổn định: sqft_above + sqft_basement gần hoặc bằng sqft_living trong dữ liệu nhà. Giữ cả ba có thể ít ảnh hưởng dự đoán đã điều chuẩn nhưng không diễn giải hệ số riêng như hiệu ứng giữ các thành phần khác không đổi nếu cấu trúc đại số không cho phép. VIF dựa vào hồi quy một đặc trưng theo các đặc trưng khác; VIF cao là tín hiệu chẩn đoán theo mục tiêu, không là quy tắc tự động xóa cột.

## Loss, độ đo và mô hình đối chứng

MAE=$n^{-1}\sum_i|y_i-\hat y_i|$ có cùng đơn vị y, ít nhạy cực trị hơn RMSE. RMSE=$\sqrt{n^{-1}\sum_i(y_i-\hat y_i)^2}$ phạt mạnh lỗi lớn. $R^2=1-\sum e_i^2/\sum(y_i-\bar y_{test})^2$ có thể âm trên tập kiểm tra nếu mô hình kém mô hình đối chứng dùng trung bình tập kiểm tra về mặt định nghĩa độ đo. Không nhầm mô hình đối chứng độ đo này với một mô hình được phép nhìn trung bình tập kiểm tra khi triển khai.

Mô hình đối chứng median tập huấn luyện tối ưu MAE hằng số; mean tập huấn luyện tối ưu squared error hằng số. So MAE của mô hình với mô hình đối chứng phù hợp và kiểm tra lỗi theo nhóm giá/khu vực, không chỉ R². MAPE không định nghĩa tốt khi y=0 và thiên lệch theo mức giá; không dùng vì dễ diễn đạt phần trăm mà bỏ điều kiện. Mục tiêu đã lấy log cần xử lý sai lệch khi đổi ngược về thang gốc khi muốn kỳ vọng theo đơn vị gốc.

## Dự báo theo thời gian và prediction interval

Holdout thời gian trả lời khả năng dự báo giai đoạn sau trong cùng quá trình. Chia random có thể cho điểm đẹp do tập huấn luyện chứa thông tin ở mọi thời kỳ, không trả lời tương lai. Cần tách theo ngày hoặc nhóm phù hợp, tránh cùng thực thể xuyên split nếu mục tiêu là thực thể mới. LAB-REG chỉ giữ lần bán cuối mỗi id và chia theo ngày duy nhất; lựa chọn này thay đổi quần thể và được công bố.

Prediction interval bao phủ giá trị cá thể mới, rộng hơn khoảng tin cậy cho trung bình có điều kiện. Công thức OLS cổ điển cần giả định; quantile regression học các quantile nhưng cần kiểm tra crossing và coverage. Conformal split tạo khoảng từ quantile phần dư trên calibration độc lập dưới exchangeability; bảo đảm đó không tự áp cho chuỗi thời gian drift. Không lấy ±1.96*RMSE và gọi là khoảng tin cậy 95% trong mọi bài.

Ví dụ giả định tập huấn luyện y=(100,200,300). Mô hình đối chứng median=200. Nếu tập kiểm tra=(150,500), dự đoán hằng (200,200), MAE=(50+300)/2=175, RMSE≈215.06. Hai độ đo khác nhau vì lỗi lớn được bình phương. Lời giải này dùng để kiểm tra định nghĩa, không là kết quả trên bản dữ liệu cố định nhà.
