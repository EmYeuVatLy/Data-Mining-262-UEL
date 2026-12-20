## Cách đọc ký hiệu trước khi thay số {.unnumbered}

|Ký hiệu|Nghĩa và cách dùng|
|---|---|
|$x_i$, $x_{ij}$|Đối tượng thứ i; hoặc giá trị đặc trưng j của đối tượng i, tùy công thức đã nêu|
|$\bar x$, $\hat y$, $\tilde x$|Trung bình; giá trị ước lượng/dự đoán; giá trị đã biến đổi như trừ trung bình|
|$\sum_i a_i$, $\prod_i a_i$|Cộng hoặc nhân các hạng theo chỉ số i trong miền đã xác định|
|$\in$, $\subseteq$, $\cup$, $\cap$, $|A|$|Thuộc; tập con; hợp; giao; số phần tử của tập A|
|$X^T$, $\|x\|_2$, $\odot$|Chuyển vị; chuẩn Euclidean; nhân từng phần tử, khác tích ma trận|
|$\arg\min$, $\arg\max$|Giá trị/nhãn của đối số làm hàm nhỏ/lớn nhất, khác giá trị min/max của chính hàm|
|$\partial L/\partial w_j$, $\nabla L$|Đạo hàm theo một tham số; vector các đạo hàm theo toàn bộ tham số|
|$P(A\mid B)$, $E[X]$|Xác suất của A khi biết B; kỳ vọng của biến X theo phân phối đang xét|

Chữ hoa/thường có thể mang ý nghĩa khác: copula C là hàm phân phối, c là mật độ; X là ma trận dữ liệu, x là một đối tượng hoặc giá trị. Ký hiệu được tái sử dụng giữa chương phải đọc theo định nghĩa tại chỗ: k trong kNN khác k số cụm, H entropy khác ma trận nút ẩn và số điều hòa. Với vector, phép bình phương thường nằm trong chuẩn hoặc theo từng phần tử khi đã chỉ rõ; không tự hiểu một công thức vô hướng thành phép nhân ma trận tùy ý.

Khi giải bài, trước hết ghi dữ kiện, đơn vị và quy ước; xác định mẫu số; thay số vào đúng công thức; giữ đủ chữ số ở bước trung gian rồi mới làm tròn kết quả; kết luận bằng lời theo phạm vi dữ liệu. Khi đọc mã, kiểm tra shape, thứ tự hàng/cột và trạng thái đã fit bên cạnh công thức. Hai thư viện dùng tên tương tự có thể khác quy ước mẫu số, log hoặc ngưỡng.
