from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
p=root/'short_guides/algorithm_summary.md'
s=p.read_text(encoding='utf-8')
changes={
 'SVM: tối đa biên và kernel':'SVM: tối đa hóa biên và kernel',
 '**Ứng dụng.** Classification phi tuyến cỡ vừa, linear SVM cho text nhiều chiều.':'**Ứng dụng.** Phân loại phi tuyến với dữ liệu cỡ vừa; SVM tuyến tính thường phù hợp văn bản nhiều chiều.',
 'không dùng complexity của SGD cho mọi SVC':'không áp chi phí của SGD tuyến tính cho mọi bộ giải SVC',
 '**Cơ chế.** Forward tính các tổ hợp tuyến tính và activation; loss so đầu ra với nhãn; backprop áp chain rule từ output về hidden; optimizer cập nhật weights/bias; lặp đến stopping.':'**Cơ chế.** Lan truyền xuôi tính các tổ hợp tuyến tính và hàm kích hoạt; hàm mất mát so đầu ra với nhãn; lan truyền ngược áp quy tắc đạo hàm hàm hợp từ đầu ra về lớp ẩn. Bộ tối ưu cập nhật trọng số và hệ số chặn, rồi lặp đến điều kiện dừng.',
 'Depth/width, activation, learning rate, batch, regularization, early stopping tương tác.':'Độ sâu và số nút, hàm kích hoạt, tốc độ học, kích thước lô, điều chuẩn và dừng sớm có tác động qua lại.',
 'Local optima/saddle, saturation, overfit, khó giải thích;':'Có thể gặp nghiệm cục bộ hoặc điểm yên ngựa, bão hòa kích hoạt, quá khớp và khó giải thích;',
 '**Bagging** lấy các bootstrap samples, fit learner riêng, rồi vote/average.':'**Bagging** lấy nhiều mẫu bootstrap (lấy mẫu có hoàn lại), huấn luyện các mô hình thành phần rồi bỏ phiếu hoặc lấy trung bình dự đoán.',
 '**Random forest** thêm random subset features ở mỗi split để giảm tương quan giữa cây.':'**Random forest** thêm bước chọn ngẫu nhiên một tập con đặc trưng ở mỗi phép chia để giảm tương quan giữa các cây.',
 '**Cơ chế.** Mỗi cây lấy mẫu, chọn ngẫu nhiên feature và split value, lặp chia đến cô lập/giới hạn.':'**Cơ chế.** Mỗi cây lấy một mẫu, chọn ngẫu nhiên đặc trưng và giá trị chia, rồi phân chia tiếp đến khi cô lập điểm hoặc đạt giới hạn.',
 '**BIRCH.** CF=(N, LS, SS) tóm tắt số điểm, tổng vector, tổng bình phương chuẩn. CF cộng được, nên centroid=LS/N và radius từ SS/N-||LS/N||².':r'**BIRCH.** CF=(N, LS, SS) tóm tắt số điểm, tổng vector và tổng bình phương chuẩn. Các bộ CF cộng được. Với SS là tổng bình phương chuẩn, tâm và bình phương bán kính là $c=LS/N$ và $R^2=SS/N-\|LS/N\|^2$.',
 '**Các vai trò.** Core có ít nhất min_samples trong lân cận eps, kể cả chính nó. Border không core nhưng gần core. Noise là điểm chưa được nối thành cụm.':'**Các vai trò.** Điểm lõi (core) có ít nhất min_samples điểm trong lân cận eps, kể cả chính nó. Điểm biên (border) không phải điểm lõi nhưng nằm trong lân cận một điểm lõi. Nhiễu (noise) là điểm chưa được nối thành cụm.',
 '**Ứng dụng.** Cụm phi lồi, nhóm vị trí, muốn không định k và có noise.':'**Ứng dụng.** Tìm cụm phi lồi hoặc nhóm vị trí, khi không muốn định trước số cụm và cần cho phép có điểm nhiễu.',
 '**LOF** dùng reachability distance để ổn định lân cận, rồi so local reachability density của điểm với density láng giềng.':'**LOF** dùng khoảng cách tiếp cận (reachability distance) để ổn định lân cận, rồi so mật độ tiếp cận địa phương của điểm với mật độ các láng giềng.',
 '**Giới hạn.** Nhiễm bất thường trong train, shift và high-dimension có thể làm miền sai; kernel training có thể tốn tài nguyên.':'**Giới hạn.** Dữ liệu tham chiếu nhiễm bất thường, thay đổi phân phối hoặc số chiều lớn có thể làm miền học không phù hợp; huấn luyện theo kernel còn có thể tốn tài nguyên.',
 'không kết luận thắng mọi miền từ một score benchmark.':'không suy ưu thế trên mọi miền từ một điểm đánh giá trên bộ dữ liệu đối chiếu.'
}
for a,b in changes.items():s=s.replace(a,b)
if 'Với H=' in s:
    target=next(x for x in s.splitlines() if x.startswith('Với H='))
    replacement=r'''Với $H=\tanh(XW_1+b_1)$, $P=\sigma(HW_2+b_2)$ và BCE trung bình:
$$\Delta_2=(P-Y)/n,\qquad \nabla W_2=H^T\Delta_2,$$
$$\Delta_1=(\Delta_2W_2^T)\odot(1-H^2),\qquad \nabla W_1=X^T\Delta_1.$$
Gradient của mỗi bias là tổng delta tương ứng theo hàng. Chỉ chia n một lần ở đầu ra. Kiểm tra kích thước mảng và đối chiếu sai phân trước khi tin một đường cong mất mát giảm.'''
    s=s.replace(target,replacement)
insert='\n**Thuật ngữ dùng chung:** feature = đặc trưng; learner/estimator = mô hình hoặc bộ học; score = điểm đánh giá; metric = độ đo; train/validation/test = tập huấn luyện/thẩm định/kiểm tra; fit = học tham số; tuning = lựa chọn siêu tham số; loss = hàm mất mát; baseline = mô hình đối chứng; leakage = rò rỉ thông tin; noise = nhiễu. Tên thuật toán, tham số và API giữ nguyên để đối chiếu notebook.\n'
if '**Thuật ngữ dùng chung:**' not in s:s=s.replace('**Ba lớp kiến thức:**',insert+'\n**Ba lớp kiến thức:**')
p.write_text(s,encoding='utf-8')
p=root/'short_guides/exam_reference.md';s=p.read_text(encoding='utf-8').replace('Scale và chiều cao ảnh hưởng khoảng cách','Thang đo và số chiều lớn ảnh hưởng khoảng cách').replace('nu không đúng mọi tỷ lệ prediction outlier','nu không đồng nhất với mọi tỷ lệ điểm được dự đoán là ngoại lệ');p.write_text(s,encoding='utf-8')
print('Short guides edited; code and math notation preserved except typesetting refinements.')
