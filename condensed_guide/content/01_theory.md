# Bản chất khai phá dữ liệu và cách đặt bài toán

## KDD, khai phá và giá trị của mẫu

Khai phá dữ liệu tìm cấu trúc hoặc mô hình có ích từ dữ liệu. Trong quy trình khám phá tri thức (knowledge discovery in databases, KDD), khai phá là một bước cùng với làm sạch, tích hợp, lựa chọn, biến đổi, đánh giá và biểu diễn tri thức [@han]. Thực tế có thể dùng tên “data mining” cho cả quy trình; khi viết báo cáo cần nói rõ nghĩa. KDD là quá trình lặp: kết quả đánh giá có thể buộc quay lại định nghĩa nhãn hoặc đơn vị quan sát.

Giả sử cửa hàng hỏi tổng doanh thu tháng trước. Đây là một phép tổng hợp có định nghĩa sẵn. Nếu hỏi những tổ hợp mặt hàng hay được mua cùng, thuật toán tìm trong không gian tập mục. Nếu hỏi dự báo khách có quay lại tuần sau, phải định nghĩa tuần, khách đang hoạt động, thời điểm tính đặc trưng và tiêu chuẩn nhãn. Không có nhãn “quay lại” tự nhiên nếu dữ liệu chỉ chứa những người đã mua; thiếu người không quay lại tạo thiên lệch chọn mẫu.

Một mẫu thú vị cần xét tính mới, độ tin cậy, tính hữu dụng và khả năng hành động, không chỉ ý nghĩa thống kê. Luật “hầu hết khách mua sản phẩm phổ biến” có thể confidence cao nhưng không mới. Một điểm bất thường có thể là lỗi nhập liệu, sự kiện hiếm hợp lệ hoặc thay đổi nghiệp vụ. Không có thuật toán nào tự biến tính bất thường thành bằng chứng gian lận. Những câu chuyện bán lẻ phổ biến trong slide chỉ nên dùng làm minh họa khi chưa có nguồn kiểm chứng tình huống.

## CRISP-DM và hợp đồng phân tích

CRISP-DM gồm hiểu kinh doanh, hiểu dữ liệu, chuẩn bị, mô hình hóa, đánh giá và triển khai. So với KDD, nó nhấn mạnh bài toán kinh doanh và vòng đời sử dụng. Ví dụ spam: đầu vào là nội dung tin nhắn mới, đầu ra là nhãn/điểm đánh giá spam, độ trễ cần thấp, lỗi chặn nhầm tin quan trọng có chi phí khác bỏ sót quảng cáo. Accuracy 95% vô nghĩa nếu 95% dữ liệu là ham và mô hình luôn dự đoán ham.

Một hợp đồng phân tích nên ghi quần thể mục tiêu, thời điểm dự báo, kỳ hạn dự báo, đơn vị quan sát, nguồn nhãn, thông tin sẵn có, độ đo, mô hình đối chứng và điều kiện không được ngoại suy. Với nhà ở, “dự báo giá giao dịch cuối mỗi căn ở giai đoạn sau trong cùng khu vực” khác “định giá mọi căn chưa từng giao dịch”. Chỉ dữ liệu bán được quan sát có thể không đại diện nhà chưa bán. Đầu ra của mô hình không tự trở thành giá trị thị trường có thể giao dịch.

## Các loại dữ liệu và hệ thống

Dữ liệu quan hệ có bảng, khóa và quan hệ. Dữ liệu giao dịch chứa tập mục có độ dài thay đổi. Kho dữ liệu tích hợp lịch sử theo chủ đề và chiều phân tích. Chuỗi thời gian có thứ tự và phụ thuộc trễ; dữ liệu panel có cả thực thể lặp và thời gian. Văn bản thường có số chiều lớn và nhiều phần tử bằng 0; đồ thị có cạnh là thông tin cốt lõi; ảnh có cấu trúc không gian; dòng dữ liệu có thể không lưu hết. Chọn mô hình phải bắt đầu từ biểu diễn phù hợp, không từ tên thuật toán đang phổ biến.

Hệ khai phá có thể phân loại theo nguồn dữ liệu, loại tri thức tìm, kỹ thuật dùng, miền ứng dụng và mức tương tác. Góc nhìn cơ sở dữ liệu chú trọng truy vấn, lưu trữ và tính toán quy mô lớn; góc nhìn thống kê chú trọng biến thiên, giả định và sai số; góc nhìn học máy chú trọng tổng quát hóa và tối ưu. Một hệ hữu ích kết hợp cả ba. Ngay cả khi mô hình phù hợp, phép nối dữ liệu sai khóa vẫn làm kết quả phân tích sai.

Thách thức phương pháp gồm kiểm định nhiều giả thuyết khi thử rất nhiều mẫu; tính không đồng nhất và thiếu dữ liệu; tương tác với tri thức miền; tính tăng trưởng theo số dòng, chiều và số giá trị phân biệt; quyền riêng tư và khả năng giải thích. Tốc độ không chỉ là thời gian `.fit()`: cần tính đọc dữ liệu, tạo đặc trưng, lựa chọn siêu tham số, kiểm tra và vận hành. Dữ liệu lớn không bù được nhãn sai có hệ thống.

## Ví dụ và tự kiểm tra

LAB-KDD cho thấy số dòng Superstore, số đơn và số khách khác nhau. Nếu tính giá trị đơn trung bình bằng `Sales.mean()`, mẫu số là dòng hàng, không phải đơn. Công thức đúng cho trung bình giá trị đơn là tổng Sales chia số Order ID distinct, với điều kiện dữ liệu đã xác định đầy đủ dòng của mỗi đơn. Nếu một đơn bị thiếu dòng, không thể “sửa” bằng đổi thuật toán.
