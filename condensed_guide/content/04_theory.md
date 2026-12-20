# Python và hệ thư viện cho khai phá dữ liệu

## Hệ thống kiểu, hàm và vector hóa

Python list chứa tham chiếu đến đối tượng, NumPy ndarray là mảng có kiểu phần tử (dtype) và kích thước theo trục (shape). `a*b` của ndarray là nhân từng phần tử; `a@b` là nhân ma trận. Broadcasting so từ chiều cuối: hai kích thước phải bằng nhau hoặc một bằng 1 [@numpy]. Với X shape (n,d), `X-X.mean(axis=0)` trừ trung bình từng cột; `axis=1` cho vector (n,) có thể không được mở rộng theo đúng trục mong muốn, cần `keepdims=True` khi trừ theo hàng.

Slice NumPy thường là view chia sẻ bộ nhớ; advanced indexing thường trả copy. Khi muốn sửa độc lập, `.copy()` tường minh. pandas Series có index, phép toán tự căn chỉnh nhãn; ghép hai Series khác index có thể sinh NaN dù cùng độ dài. Không gán bằng chained indexing; dùng `.loc[mask, column]` để ý định rõ và tương thích thay đổi copy-on-write. Dtype object thường báo trộn số và chuỗi, cần kiểm tra trước khi model nhận dữ liệu.

Hàm nên nhận dữ liệu qua tham số và trả kết quả, không âm thầm dựa vào biến toàn cục. Trong notebook, state ẩn là nguồn lỗi: chạy cell cuối sau khi đã chạy một phiên cũ có thể thành công dù Run all mới sẽ thất bại. Vì vậy bản bàn giao chạy từ kernel và thư mục sạch. Random generator cục bộ tốt hơn liên tục thay global seed của thư viện không liên quan.

## Đọc dữ liệu, groupby, merge và pivot

`read_csv` đọc dấu phân cách ngoài ô, không tự hiểu rằng chuỗi trong cột Transaction là danh sách mặt hàng. `read_excel` cần engine như openpyxl; Excel có thể chứa header lệch, ô merge hoặc dòng tổng, nên luôn xem schema và vài hàng. Date parsing cần format rõ khi có thể: 01/02 dễ bị hiểu là ngày 1 tháng 2 hoặc ngày 2 tháng 1.

`groupby` tạo các nhóm theo khóa rồi aggregate; `transform` trả kết quả theo từng hàng gốc để tính tỷ trọng nhóm. `pivot` đòi cặp khóa duy nhất; `pivot_table` có aggregate nên có thể che dữ liệu trùng nếu dùng mà không kiểm tra. Merge many-to-many tạo tích các cặp khớp: hai dòng A ở trái và ba dòng A ở phải sinh sáu dòng. Dùng `validate='many_to_one'` khi dimension phải duy nhất [@pandas]. Không loại duplicate khóa một cách mù quáng để ép merge chạy.

Trong LAB-OLAP, dimension sản phẩm dùng tổ hợp thuộc tính thực có trong bản dữ liệu cố định. Đây là lựa chọn cho bài học, không thay thiết kế slowly changing dimension trong hệ thực tế. Kiểm tra số dòng và tổng measure trước/sau join là các bất biến quan trọng. Nếu key thiếu, left join giữ dòng nhưng thêm null dimension; inner join có thể âm thầm mất doanh thu.

## Vai trò từng thư viện

NumPy cung cấp ndarray, vector hóa và đại số tuyến tính; pandas quản lý bảng có nhãn; SciPy có khoảng cách, phân phối xác suất, kiểm định và linkage; Matplotlib là lớp figure/axes để điều khiển biểu đồ; Seaborn hỗ trợ thống kê trực quan theo DataFrame. Biểu đồ Seaborn có thể aggregate ngầm, nên biết hàm đang vẽ raw observations, estimator hay khoảng bất định.

scikit-learn dùng giao diện estimator: `fit` học, `transform` đổi biểu diễn, `predict` cho nhãn/giá trị, `decision_function` cho điểm đánh giá, `predict_proba` cho xác suất ước lượng. Điểm đánh giá không tự là xác suất. Pipeline bảo đảm cùng chuỗi biến đổi khi dự đoán và CV; ColumnTransformer xử lý nhóm cột khác nhau. mlxtend hỗ trợ transaction encoding và frequent patterns; API `association_rules` được giữ ở phiên bản đã thử [@mlxtend]. openpyxl đọc workbook, NetworkX xử lý graph; SQLite thuộc thư viện chuẩn Python, không cần máy chủ.

`n_jobs` không luôn làm nhanh hơn vì overhead và tranh chấp luồng. Mảng khoảng cách (n,n) dùng O(n²) bộ nhớ; n=100,000 cần khoảng 80 GB chỉ cho float64 matrix. Không gọi cdist trên toàn dữ liệu lớn vì thấy code ví dụ nhỏ chạy được. Dùng chunking, neighbor index phù hợp, MiniBatch hoặc biểu diễn thưa khi cần. Bản giáo dục ưu tiên nhìn rõ cơ chế trên mẫu nhỏ, không tuyên bố có khả năng production.
