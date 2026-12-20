# Tập mục thường xuyên, luật kết hợp và mẫu nâng cao

## Định nghĩa và các phép đo

Với cơ sở n giao dịch, support của itemset X là $s(X)=|\{t:X\subseteq t\}|/n$. Luật $A\to B$ yêu cầu A và B không giao nhau, cả hai đều không rỗng. Support luật là $s(A\cup B)$, confidence=$s(A\cup B)/s(A)$, lift=$s(A\cup B)/[s(A)s(B)]$. Confidence có hướng; lift đối xứng với việc đổi A và B trong cặp cố định. Luật không diễn đạt thứ tự mua hoặc quan hệ nhân quả.

Leverage=$s(A\cup B)-s(A)s(B)$ biểu thị chênh tỷ lệ so độc lập. Conviction=$(1-s(B))/(1-conf)$ khi mẫu số dương; trường hợp confidence=1 có giới hạn vô hạn hoặc suy biến cần xem s(B). Kulczynski là trung bình của hai độ tin cậy có điều kiện; cosine tập mục là $s(AB)/\sqrt{s(A)s(B)}$. Chọn phép đo phải xét null transactions và mất cân bằng tỷ lệ nền.

Với 5 giỏ ABC,AB,AC,BC,ABC: số đếm A=B=C=4, số đếm AB=AC=BC=3, số đếm ABC=2. Luật A→B có support 0.6, confidence 0.75, lift 0.9375 và leverage -0.04. B phổ biến 80%, nên biết A không cải thiện cơ hội gặp B. Đây là phản ví dụ cho quan niệm “confidence cao là liên hệ dương”. LAB-APR tính và kiểm tra bằng code.

## Apriori: sinh và tỉa ứng viên

Nếu X phổ biến, mọi tập con của X phổ biến; tương đương nếu X không phổ biến thì mọi tập chứa X không phổ biến. Chứng minh: mọi giao dịch chứa Y⊇X cũng chứa X, nên số đếm(Y)≤số đếm(X). Thuộc tính phản đơn điệu này cho phép tỉa, không cần giả định các mặt hàng xuất hiện độc lập.

Thuật toán: đếm singleton để có L1; join các tập trong L(k-1) tạo ứng viên k mục; prune ứng viên nếu một tập con k-1 không thuộc L(k-1); scan giao dịch để đếm; giữ ứng viên đủ ngưỡng; lặp đến khi level rỗng. Với min_count=2 trong ví dụ, L1 có 3 tập, L2 có 3 và L3 có 1. Nếu min_count=4, L2 rỗng nên không tạo ABC. Min_support thực số phải đổi ngưỡng theo ceil(n*s), lưu ý sai số số thực quanh ranh giới.

Không có một complexity thấp áp cho mọi dữ liệu: số tập mục thường xuyên có thể mũ theo số item, vì chính output lớn. Apriori tốn nhiều lượt scan và ứng viên; hash tree, partitioning, lấy mẫu và transaction reduction giảm một số chi phí trong các bối cảnh cụ thể. Không báo O(n) chỉ vì một vòng đếm singleton là tuyến tính.

## FP-growth: nén tiền tố và cây điều kiện

FP-tree loại item không phổ biến, sắp item trong mỗi giỏ theo thứ tự support toàn cục và chèn đường đi với số đếm. Các giỏ có tiền tố chung chia sẻ nút, nhưng cùng item ở nhánh khác là nút khác. Header table liên kết các nút cùng item để lấy cơ sở mẫu có điều kiện. Khai phá từng hậu tố từ item ít phổ biến, dựng cây điều kiện có trọng số và đệ quy, không sinh ứng viên level như Apriori [@mlxtend].

Trong ví dụ ABC,AB,AC,BC,ABC với tie-break A<B<C, hai giỏ ABC chung đường A→B→C. Đếm root child A là 4, child B dưới A là 3, C dưới AB là 2; nhánh A→C có count1 và root→B→C có count1. Conditional base của C gồm AB:2, A:1, B:1. Số đếm A trong base=3, B=3, AB=2; từ đó khôi phục AC,BC,ABC. Không cộng số đếm của tổ tiên thay trọng số của nút C, vì sẽ đếm quá mức.

LAB-FP tự cài header theo danh sách nút và đệ quy cây. Nó đối chiếu mọi tập phổ biến và số đếm với Apriori ở năm ngưỡng; không chỉ so số lượng pattern. Trên bakery, LAB-BASKET so cả hai thư viện và kiểm tra một số luật bằng đếm trực tiếp. Thời gian nhỏ trên bản dữ liệu cố định 298 giỏ không chứng minh FP-growth luôn nhanh hơn.

## Tập đóng, tập tối đại, Eclat và khai phá có ràng buộc

Tập mục đóng (closed itemset) không có tập chứa thực sự nào có cùng support. Tập thường xuyên tối đại (maximal frequent itemset) không có tập chứa thực sự nào còn thường xuyên. Các tập tối đại tạo biểu diễn gọn hơn nhưng làm mất support của tập con; các tập đóng giữ đủ thông tin để khôi phục support của tập con thường xuyên qua phép đóng. Trong ví dụ năm giỏ với ngưỡng đếm 2, ABC là tối đại; các tập đơn và cặp cũng đóng vì số đếm của chúng khác mọi tập chứa. Không dùng riêng các tập tối đại thay bảng support đầy đủ khi cần tính mọi confidence.

Eclat dùng biểu diễn dọc: mỗi tập mục X gắn với tập mã giao dịch T(X) chứa nó, với $T(X\cup Y)=T(X)\cap T(Y)$. Số đếm của hợp hai tập mục bằng số phần tử trong giao hai tập mã giao dịch. Ví dụ T(A)={1,2,3,5}, T(B)={1,2,4,5}, nên T(AB)={1,2,5} và số đếm AB bằng 3. Cách này thay việc quét lại các giỏ bằng phép giao tập; hiệu quả phụ thuộc mật độ, cách nén và độ dài danh sách. Diffset lưu phần chênh giữa các tập mã giao dịch để tiết kiệm bộ nhớ trong một số trường hợp.

Ràng buộc đơn điệu như “chứa ít nhất một mặt hàng sữa” khi đã đúng thì mọi tập chứa vẫn đúng. Ràng buộc phản đơn điệu như “tổng giá không vượt ngân sách”, với giá từng mặt hàng không âm, cho phép tỉa mọi tập chứa khi đã vượt ngân sách. Ràng buộc có thể kiểm tra trực tiếp trên từng mục (succinct constraint) cho phép lọc sớm; ràng buộc chuyển đổi (convertible constraint) có tính đơn điệu thích hợp sau khi sắp mục theo một thứ tự phù hợp. Không phải mọi điều kiện đều lọc sớm được: “giá trung bình ít nhất bằng a” không phản đơn điệu tổng quát vì thêm một mặt hàng đắt có thể làm một tập đang không đạt trở thành đạt.

Khai phá đa mức dùng phân cấp khái niệm, có thể đặt ngưỡng support khác nhau theo cấp sản phẩm. Luật đa chiều kết hợp các thuộc tính như nhóm tuổi và loại hàng; nếu dùng để dự đoán, quy tắc rời rạc hóa phải học trong train. Các mẫu rất dài có thể gây bùng nổ ứng viên; kỹ thuật hợp nhất mẫu, khai phá xấp xỉ hoặc nén đánh đổi mục tiêu và độ đầy đủ. Khi khảo sát hàng triệu luật, cần lọc theo câu hỏi, loại luật dư thừa và kiểm chứng trên dữ liệu riêng để hạn chế kết luận tình cờ.
