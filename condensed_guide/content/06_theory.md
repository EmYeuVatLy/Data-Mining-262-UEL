# Kho dữ liệu, cube và tổng quát hóa

## Kho dữ liệu và mô hình đa chiều

Kho dữ liệu (data warehouse) là kho tích hợp hướng chủ đề, có lịch sử và được tổ chức phục vụ phân tích. OLTP tối ưu giao dịch ngắn, cập nhật và tính toàn vẹn; OLAP tối ưu đọc, tổng hợp, nhiều chiều và lịch sử. ETL biến đổi trước khi nạp; ELT nạp trước rồi biến đổi trong nền lưu trữ/tính toán. ELT không chỉ dành cho data lake và ETL không tự bảo đảm sạch; đây là lựa chọn kiến trúc và quản trị.

Mô hình sao (star schema) có bảng sự kiện (fact) ở trung tâm và các bảng chiều (dimension) tương đối phẳng. Mô hình bông tuyết (snowflake) chuẩn hóa chiều thành nhiều bảng; chòm sao sự kiện (fact constellation) có nhiều bảng sự kiện chia sẻ các chiều. Mức chi tiết của một hàng (grain) phải được xác định trước các độ đo (measure): một dòng hóa đơn khác một đơn hàng; tồn kho theo ngày là đại lượng trạng thái, khác luồng bán hàng. Các chiều dùng chung định nghĩa (conformed dimensions) cho phép so chéo fact có cùng định nghĩa thời gian/sản phẩm.

Measure additive cộng được trên mọi chiều phù hợp, ví dụ số lượng dòng hàng; semi-additive như tồn kho không cộng theo thời gian; non-additive như distinct customer hoặc margin cần tính từ thành phần. AVG là algebraic vì giữ sum/số đếm; median là holistic trong thiết kế tổng hợp chính xác tổng quát. Average of averages chỉ đúng khi trọng số bằng nhau hoặc đã dùng trọng số.

Ví dụ cửa hàng A có hai đơn 100 và 200, B có một đơn 900. Trung bình chung=1200/3=400, không phải (150+900)/2=525. Một cuboid chỉ giữ AVG mà mất số đếm không thể roll-up chính xác khi nhóm khác cỡ. LAB-OLAP bảo toàn Sales qua ETL rồi truy vấn SQL theo year/region/category.

## Các thao tác OLAP và triển khai

Roll-up tăng cấp tổng hợp, ví dụ ngày→tháng→năm; drill-down làm ngược nếu giữ chi tiết; slice cố định một chiều; dice chọn một vùng nhiều điều kiện; pivot đổi cách trình bày trục. Drill-through mở bản ghi chi tiết từ ô tổng hợp khác drill-down theo hierarchy. Những thao tác này do người dùng chọn chiều/mức, trong khi khai phá tìm mẫu tự động có thể chạy trên cube hoặc bảng.

ROLAP dùng quan hệ và SQL, MOLAP lưu cấu trúc đa chiều, HOLAP kết hợp. Materialize full cube giảm độ trễ truy vấn nhưng tăng lưu trữ/cập nhật; partial materialization chọn cuboid theo workload; no materialization tính khi cần. Bitmap index phù hợp một số cột số giá trị phân biệt thấp và tác vụ đọc, nhưng chi phí cập nhật và đặc điểm engine ảnh hưởng lựa chọn. Không thể suy kết luận hiệu năng chỉ từ tên kiến trúc.

Với d chiều, lattice có $2^d$ tập chiều, nhưng tổng số ô thực phụ thuộc số giá trị phân biệt, mức độ thưa và số dòng. Full cube 10 chiều có 1024 cuboid, không có nghĩa chỉ 1024 ô. Iceberg cube chỉ giữ ô vượt ngưỡng aggregate. Khi aggregate là số đếm không âm, nếu một ô chi tiết đủ điều kiện thì ô tổng quát cha cũng đủ; số đếm của ô con không vượt cha, nhờ đó có thể prune. Với SUM có số âm, tính phản đơn điệu mong muốn có thể không giữ.

## BUC, MultiWay, Star-Cubing và query nâng cao

MultiWay aggregation chia mảng thành chunk và phối hợp tính nhiều chiều để tái sử dụng kết quả; hữu ích khi cấu trúc mảng/độ đặc phù hợp. BUC duyệt phân hoạch top-down trên tập chiều, chia theo giá trị, kiểm tra ngưỡng rồi đệ quy; hữu ích cho iceberg thưa. Star-Cubing kết hợp chia sẻ cây, star reduction và aggregation nhằm giảm trùng tính. Đây là các chiến lược thực thi, không phải chỉ các vòng groupby có tên khác [@han, ch. 5].

Minh họa BUC: ba dòng (N,A),(N,A),(S,B), minsup=2. Ô N count2 được mở rộng và giữ (N,A) count2; nhánh S count1 bị prune. Apex count3 và các tổng theo Category phải được xét trong quá trình duyệt đầy đủ, không bị mất chỉ vì duyệt Region trước. Một demo chỉ lọc groupby full detail không tạo đủ iceberg cube các tập chiều.

Shell fragments tiền tính trên các nhóm ít chiều để trả truy vấn subspace, tránh full cube. Lấy mẫu cube ước lượng aggregate kèm bất định, không chính xác như full scan. Discovery-driven analysis dùng độ lệch khỏi kỳ vọng theo nhiều đường drill-down; phần dư lớn gợi nơi cần xem, không tự là bằng chứng sai phạm. Ranking cube hỗ trợ top-k theo measure; tiêu chuẩn tie và workload phải rõ.

## Attribute-oriented induction và so sánh lớp

Concept hierarchy tổng quát hóa city→region→country hoặc age→age band. AOI bỏ thuộc tính không thể tổng quát hữu ích, nâng mức thuộc tính nhiều giá trị, gộp các tuple giống sau tổng quát và tích lũy trọng số. Ngưỡng số giá trị và số dòng kiểm soát độ gọn nhưng phải cân bằng khả năng diễn giải. Quy tắc mức cao có thể che nhóm nhỏ khác biệt.

Đặc trưng hóa mô tả một lớp mục tiêu; discrimination so lớp mục tiêu với lớp đối chiếu bằng cùng cấp khái niệm và mẫu số. Ví dụ 60% nhóm Consumer ở vùng West không có nghĩa 60% khách West là Consumer: hai xác suất có điều kiện đảo chiều. LAB-AOI tính within-segment share bằng `transform('sum')` để mẫu số khớp câu hỏi. Cần ghi đang đếm dòng, khách hay doanh thu.
