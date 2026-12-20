# Chuỗi, văn bản, đồ thị và dữ liệu phức tạp

## Chuỗi thời gian, dòng dữ liệu và sequential patterns

Time series có autocorrelation, trend, seasonality và thay đổi chế độ. Đặc trưng lag1 của ngày t là y(t-1); rolling mean phải shift trước để không dùng y(t). Forecast horizon quyết định dữ liệu biết: dự báo từng bước có thể dùng actual ngày trước khi ngày đó đã diễn ra; dự báo một tháng từ hôm nay không được dùng actual của các ngày tương lai làm lag. LAB-TIME công bố đây là one-step evaluation với lag thực quan sát.

Seasonal naive dự đoán bằng cùng ngày mùa trước là mô hình đối chứng mạnh và rẻ. Không bỏ mô hình đối chứng rồi xem một regression bất kỳ là tiến bộ. Ngày vắng trong dữ liệu có thể là không bán hoặc không ghi nhận; reindex rồi fill 0 là giả định, không thực tế tự có. Bài thực hành giữ missing và chỉ dùng hàng có lịch sử đủ, đồng thời nêu quần thể ngày bị giới hạn.

Dòng dữ liệu không thể luôn lưu hết, nên dùng thống kê cập nhật, lấy mẫu hồ chứa (reservoir sampling), sketches và cửa sổ. Welford cập nhật số đếm n, delta=x-mean_old, mean_new=mean_old+delta/n, M2_new=M2_old+delta*(x-mean_new); phương sai mẫu=M2/(n-1). Nó ổn định hơn phép trừ hai số tổng bình phương lớn trong nhiều trường hợp và cần O(1) state cho một biến. Drift cần đổi cách học hoặc cửa sổ, không chỉ cập nhật mean mãi mãi.

Sequential pattern có thứ tự. Mẫu A→B xuất hiện khi có vị trí A trước B, không nhất thiết liền nhau trừ khi định nghĩa gap yêu cầu. Giỏ {A,B} không xác định thứ tự. PrefixSpan chiếu database theo tiền tố để tăng trưởng mẫu; SPADE dùng biểu diễn vertical với thông tin vị trí; brute-force subsequences tăng mũ theo độ dài. LAB-SEQUENCE chỉ liệt kê tới độ dài3 trên chuỗi nhỏ và đếm một lần mỗi chuỗi.

## Văn bản và web

Bag-of-words bỏ thứ tự dài; n-grams giữ thứ tự cục bộ. TF-IDF gán trọng số theo tần suất trong document và độ hiếm giữa documents; công thức IDF cụ thể có làm trơn phụ thuộc thư viện. Vocabulary, min_df và IDF phải fit trong tập huấn luyện. Tokenization tiếng Việt cần xử lý từ nhiều âm tiết và dấu, khác tiếng Anh trong spam bản dữ liệu cố định. Không dùng kết quả spam tiếng Anh để khẳng định đã hiểu tiếng Việt.

Stemming cắt hình thái theo heuristic, lemmatization dùng phân tích từ vựng/ngữ pháp; stopword removal có thể làm mất phủ định quan trọng. TF-IDF + linear model là mô hình đối chứng mạnh cho nhiều bài thưa, không cần luôn dùng deep model. Text clustering theo cosine cần kiểm tra zero vector. Web content mining phân tích nội dung; structure mining phân tích links; usage mining phân tích logs và phiên truy cập. Crawl phải tuân phạm vi truy cập, không làm notebook mặc định phụ thuộc endpoint có thể ngừng hoạt động.

## Graph, recommendation và không gian

Đồ thị có nút, cạnh, hướng, trọng số và có thể nhiều loại quan hệ. Degree đếm kết nối, weighted degree tổng trọng số; PageRank còn xét cấu trúc các nút gửi link, phụ thuộc damping và xử lý các nút không có cạnh đi ra. Betweenness dựa đường đi ngắn nên có thể khác vai trò nghiệp vụ nếu luồng thực không đi theo shortest path. Modularity communities là kết quả theo objective, không nhãn đối chiếu đáng tin cậy.

Graph giỏ hàng trong LAB-GRAPH đặt edge weight bằng số giỏ có cả hai item. Mặt hàng phổ biến tự có degree cao, nên cần null model hoặc chuẩn hóa trước kết luận association mạnh. Gợi ý item-item dựa co-occurrence là demo, chưa được đánh giá recommendation quality. Hệ thật cần tập huấn luyện/tập kiểm tra theo thời gian hoặc user, chỉ số precision@k/recall@k/NDCG, bài toán thiếu lịch sử khi người dùng hoặc mặt hàng mới xuất hiện, exposure bias và diversity; không dùng RMSE ratings như thước đo duy nhất cho mọi mục tiêu.

Tọa độ latitude/longitude trên cầu cần độ đo thích hợp. Haversine dùng radian, eps cho bán kính r là r/R_Earth. DBSCAN eps=1/6371 tương ứng xấp xỉ 1km nếu R_Earth=6371km; đây là mô hình cầu gần đúng, không thay khoảng cách đường đi. Spatial autocorrelation làm split random dễ lạc quan khi lân cận tập huấn luyện/tập kiểm tra quá gần; nên xem spatial holdout nếu dùng để dự đoán vùng mới.

## Đa phương tiện, sinh học và pattern phức tạp

Ảnh là tensor không gian, âm thanh có thời gian/tần số; biểu diễn raw pixel Euclidean không bất biến góc nhìn/ánh sáng. PCA tái tạo digits trong LAB-GRAPH tối ưu tái tạo MSE, không bảo đảm giữ ngữ nghĩa tốt nhất cho mọi tác vụ. Trích xuất đặc trưng, transfer representation và sequence model là các mở rộng cần dữ liệu và đánh giá riêng; không có lý do khẳng định hardware speedup từ notebook CPU này.

Trong sinh học, đếm k-mer tìm motif ngắn là bước mô tả; alignment xét match/mismatch/gap và quy tắc tính điểm; gene expression clustering có số chiều lớn và batch effects. LAB-SEQUENCE dùng DNA tạo để học đếm 3-mer, không nhận kết quả sinh học hoặc lâm sàng. Dữ liệu sinh học thật cần metadata, kiểm soát batch và quyền sử dụng; không suy chức năng chỉ từ một motif xuất hiện nhiều.
