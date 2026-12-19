"""Biên tập câu chữ; bảo vệ code, công thức, trích dẫn và đường dẫn."""
from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
terms={
 'train error':'sai số huấn luyện','test error':'sai số trên tập kiểm tra',
 'random split':'chia dữ liệu ngẫu nhiên','time split':'chia theo thời gian','group split':'chia theo nhóm',
 'feature engineering':'thiết kế đặc trưng','selection bias':'thiên lệch chọn mẫu',
 'selection leakage':'rò rỉ thông tin trong bước chọn đặc trưng',
 'global optimum':'nghiệm tối ưu toàn cục','local optimum':'nghiệm tối ưu cục bộ',
 'local optima':'các nghiệm tối ưu cục bộ',
 'conditional pattern base':'cơ sở mẫu có điều kiện',
 'conditional tree':'cây điều kiện','frequent itemset':'tập mục thường xuyên',
 'frequent set':'tập phổ biến','frequent subsets':'các tập con phổ biến',
 'node':'nút','nodes':'các nút','dataset':'bộ dữ liệu','datasets':'các bộ dữ liệu',
 'snapshot':'bản dữ liệu cố định','feature':'đặc trưng','features':'các đặc trưng',
 'baseline':'mô hình đối chứng','metric':'chỉ số đánh giá','metrics':'các chỉ số đánh giá',
 'train':'tập huấn luyện','test':'tập kiểm tra','validation':'tập thẩm định',
 'fold':'phần chia','folds':'các phần chia','tuning':'lựa chọn siêu tham số',
 'leakage':'rò rỉ thông tin','variance':'phương sai','covariance':'hiệp phương sai',
 'correlation':'tương quan','posterior':'xác suất hậu nghiệm','prior':'xác suất tiên nghiệm',
 'likelihood':'hàm hợp lý','intercept':'hệ số chặn','slope':'hệ số góc',
 'residual':'phần dư','residuals':'các phần dư','threshold':'ngưỡng',
 'overfit':'quá khớp','underfit':'khớp thiếu','outlier':'điểm ngoại lệ',
 'outliers':'các điểm ngoại lệ','probability':'xác suất','score':'điểm đánh giá',
 'range':'khoảng biến thiên','density':'mật độ','sparse':'thưa','dense':'đặc',
 'cardinality':'số giá trị phân biệt','sparsity':'mức độ thưa',
 'smoothing':'làm trơn','sampling':'lấy mẫu','regularization':'điều chuẩn',
 'regularize':'điều chuẩn','scale':'thang đo','scaling':'biến đổi thang đo',
 'preprocessing':'tiền xử lý','misclassification':'phân loại sai',
 'traversal':'quá trình duyệt','candidate':'ứng viên','candidates':'các ứng viên',
 'superset':'tập chứa','supersets':'các tập chứa','prefix':'tiền tố','suffix':'hậu tố',
 'reconstruction':'tái tạo','convergence':'sự hội tụ','initialization':'khởi tạo',
 'benchmark':'bộ dữ liệu đối chiếu','benchmarks':'các bộ dữ liệu đối chiếu',
 'domain shift':'thay đổi phân phối giữa các miền dữ liệu','ground truth':'nhãn chuẩn đối chiếu',
 'capacity review':'năng lực xử lý cảnh báo','provenance':'thông tin nguồn gốc',
 'core':'điểm lõi','border':'điểm biên','noise':'nhiễu',
 'conditional confidence':'độ tin cậy có điều kiện','count':'số đếm',
 'confidence interval':'khoảng tin cậy','multiple testing':'kiểm định nhiều giả thuyết',
 'dimensionality':'số chiều','missingness':'cơ chế thiếu dữ liệu','sampling frame':'khung lấy mẫu',
 'complete-case':'phân tích các dòng đầy đủ','drop column':'xóa cột','drop rows':'xóa dòng',
 'mean imputation':'điền bằng trung bình','missing indicator':'biến chỉ báo thiếu',
 'currency':'đơn vị tiền tệ','cold-start':'thiếu lịch sử ở người dùng hoặc mặt hàng mới',
 'accuracy':'độ chính xác phân loại','precision':'độ chuẩn xác','recall':'độ bao phủ',
}
protected=re.compile(r'(```[\s\S]*?```|`[^`\n]*`|\$\$[\s\S]*?\$\$|\$[^$\n]+\$|\[@[^\]]+\]|https?://\S+|“[^”]*”|"[^"\n]*")')
pattern=re.compile(r'(?<![\w-])('+'|'.join(re.escape(k) for k in sorted(terms,key=len,reverse=True))+r')(?![\w-])',re.I)
def humanize_text(original):
    blocks=protected.split(original)
    for i in range(0,len(blocks),2):
        def replace(m):
            key=m.group(0);value=terms[key.lower()]
            return value[0].upper()+value[1:] if key[0].isupper() else value
        blocks[i]=pattern.sub(replace,blocks[i])
    revised=''.join(blocks)
    for a,b in [('tập tập huấn luyện','tập huấn luyện'),('tập tập kiểm tra','tập kiểm tra')]:revised=revised.replace(a,b)
    assert protected.findall(revised)==protected.findall(original)
    return revised

if __name__=='__main__':
    reports=[]
    for name in ['book_part1.md','book_part2.md','book_part3.md','book_exams.md']:
        p=root/'tools'/name;original=p.read_text(encoding='utf-8')
        revised=humanize_text(original)
        p.write_text(revised,encoding='utf-8')
        reports.append({'file':name,'sections':len(re.findall(r'^#{1,3} ',original,re.M))})
    (root/'validation/editorial_review.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf-8')
    print(reports)
