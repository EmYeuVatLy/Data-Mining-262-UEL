from pathlib import Path
import json,zipfile,shutil,nbformat,re,datetime
root=Path(__file__).resolve().parents[1]
def write(rel,text):
 p=root/rel;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(text,encoding='utf-8')
check=json.loads((root/'validation/automated_checks.json').read_text(encoding='utf-8'))
assert not check['latex_problems'] and not check['outside_page_safe_bounds'] and not check['near_blank_pages']
nb=nbformat.read(root/'colab/Data_Mining_Master_Colab.ipynb',4)
images=sum('image/png' in o.get('data',{}) for c in nb.cells if c.cell_type=='code' for o in c.outputs)
assert images==10,images
execution=json.loads((root/'validation/execution_github.json').read_text(encoding='utf-8'))
zip_execution=json.loads((root/'validation/execution_zip.json').read_text(encoding='utf-8'))
assert execution['executed']==33 and zip_execution['executed']==33
repo=root.parent/'Data-Mining-with-Python'
with zipfile.ZipFile(root/'data/Data_Mining_Data.zip') as z:
 for name in z.namelist():assert z.read(name)==(repo/name).read_bytes()
write('validation/execution_report.md',f'''# Báo cáo thực thi notebook

- Bản cuối: {check['notebook_total_cells']} cell, {execution['executed']}/{execution['code_cells']} cell code đã chạy từ kernel Python mới, không exception trong notebook.
- Cơ chế dữ liệu GitHub: tải lại từ commit 3104f0c26666586356e4dbb5943be734c251c5c6 trong thư mục làm việc mới. Lần cuối mất {execution['seconds']:.2f} giây trên máy kiểm tra, không tính như cam kết thời gian Colab.
- Cơ chế ZIP: {zip_execution['executed']}/{zip_execution['code_cells']} cell code chạy trong thư mục mới; {zip_execution['seconds']:.2f} giây. 8 tệp ZIP đối chiếu byte với snapshot local, không sửa dữ liệu gốc.
- Đã lưu 10 ảnh biểu đồ trực tiếp trong output notebook, bên cạnh các bảng HTML và output văn bản; PDF/PNG biểu đồ cũng có trong outputs.
- Môi trường: Python 3.13 trên Windows, các phiên bản cụ thể ở colab/environment-tested.txt. Kernel do nbclient khởi tạo; notebook được nbformat.validate và compile từng code cell.
- Code in trong PDF lấy từ đúng cell notebook; kiểm tra chuỗi nguồn .py khớp notebook. Bản in có ký hiệu [cont] khi ngắt dòng; dùng .ipynb/.py để sao chép code.
- Đối chiếu cơ chế tự cài: gradient với sai phân; PCA với SVD/sklearn; k-means/DBSCAN với thư viện theo objective/ARI; Apriori/FP-growth/Eclat theo tập và số đếm; Bernoulli Bayes theo posterior.
- Có kiểm tra split, trùng nội dung spam, thứ tự ngày nhà ở, bảo toàn số dòng/tổng sau join và điều kiện metric phân cụm. Tập test không dùng chọn model spam hoặc alpha Ridge.
- Windows phát cảnh báo Proactor event loop từ zmq của trình thực thi. Đây là cảnh báo của hạ tầng runner; không có cell lỗi. Không tắt warning của mô hình để che hội tụ.

## Giới hạn kiểm chứng

Chưa chạy trực tiếp trong runtime Google Colab, chưa mount Drive và chưa kiểm thử tương tác hộp upload trên giao diện Colab. Luồng ZIP được thử bằng đường dẫn ZIP local với cùng hàm đọc/giải nén. Link Colab trỏ tới notebook GitHub, không tự tạo một bản riêng trên Drive người dùng.

Chưa nghiệm thu chế độ extended như một lần chạy riêng. Kết quả chính là standard. Nguồn thu thập ban đầu của từng dataset chưa xác minh độc lập. Các thí nghiệm benchmark/toy, fairness và anomaly không xác nhận kết quả nghiệp vụ hoặc nhân quả. Xem scope trong giáo trình và coverage_matrix.csv.
''')
write('validation/pdf_review.md',f'''# Kiểm tra PDF

- Công cụ build: XeLaTeX/MiKTeX, 3 lượt thành công từ mã nguồn bàn giao. PDF có {check['pdf_pages']} trang, {check['chapters']} chương tính cả đối chiếu/thực hành/đề ôn.
- Log cuối không có Overfull, Missing character, undefined citations/references, multiply-defined labels hoặc yêu cầu chạy lại.
- Render đủ {check['rendered_pages']} trang ở scale 1.25 bằng PyMuPDF; xem toàn bộ qua {check['contact_sheets']} contact sheets. Mở thêm trang độ phân giải đầy đủ để đọc công thức, bảng tính, lời giải và code.
- Các trang được xem kỹ gồm phần gradient, bảng kết quả spam/nhà ở, FP-tree, thống kê mô tả, k-means tính tay, PCA tính tay và copula/code cuối. Các phiên bản trung gian được sửa rồi render lại.
- Kiểm tra tự động không thấy span vượt vùng trang an toàn, ký tự thay thế U+FFFD hoặc trang gần trắng. Kiểm tra bằng mắt không thấy chữ/bảng/code chồng nhau hoặc bị cắt.
- Font văn bản/toán trong bản LaTeX được nhúng; hình Matplotlib có glyph Type3 nội tại nên không yêu cầu font hệ thống ở máy đọc. Dấu tiếng Việt được đối chiếu trong ảnh và chữ trích xuất.
- Bảng dài tự lặp header khi sang trang; code xuống dòng hiển thị bằng [cont]. Thân bài 11pt, code 9pt, A4 và lề 2.25cm. Không nén toàn bảng thành ảnh nhỏ.
- Trắc nghiệm: 12 câu có đáp án chọn và giải thích phương án. Tự luận/phân tích quy trình: 12 câu có mạch suy luận, công thức/bảng trung gian khi phù hợp và thang điểm riêng. Các trang này được kiểm tra sau lần viết lại cuối.

Các cảnh báo Underfull còn lại không biểu thị tràn; các vị trí tương ứng đã được rà qua ảnh. Kiểm tra trình bày không thay thế một đợt phản biện khoa học độc lập; các phạm vi chưa triển khai đầy đủ được ghi trong ma trận.
''')
write('validation/editorial_review.md','''# Biên tập tiếng Việt và hình thức lời giải

Áp dụng nguyên tắc của Humanizer, phiên bản 5.0.0 đọc từ https://github.com/blader/humanizer/blob/main/SKILL.md, kết hợp yêu cầu văn phong học thuật tiếng Việt của người học. Đây là biên tập để rõ nghĩa, không nhằm che nguồn gốc nội dung hay vượt công cụ nhận diện.

- Rà thuật ngữ và cấu trúc diễn đạt trong 111 đề mục của các bản thảo ban đầu; bổ sung sổ tay API, rồi viết lại riêng phần đề và lời giải theo yêu cầu cuối.
- Giải nghĩa train/validation/test, feature, variance/covariance, threshold, baseline và leakage bằng tiếng Việt. Giữ tên hàm/tham số để tra thư viện; không dịch các API thành tên không tồn tại.
- Chỉnh thủ công các vị trí dịch theo từ có thể làm sai ngữ cảnh, như metric khoảng cách, scale dùng như động từ, chất lượng dữ liệu và likelihood. Không dựa hoàn toàn vào phép thay từ tự động.
- Code, công thức, đường dẫn, trích dẫn và lời trích nguyên văn được bảo vệ khi sửa văn xuôi. Các sửa số học là một bước kiểm tra riêng; 18 phép tính được ghi ở math_audit.json.
- Trắc nghiệm được viết theo chọn đáp án và loại phương án; tự luận trình bày liên tục từ giả thiết tới kết luận, không thay bài làm bằng gạch đầu dòng hoặc đáp số. Thang điểm đặt cuối từng lời giải.
- Các mô hình/ví dụ có tên tiếng Anh được giữ hoặc chú giải, không tạo cam kết nhân quả, độ chính xác hay phạm vi vượt kết quả thực nghiệm.
''')
write('validation/README.md','''# Hồ sơ kiểm tra

- [execution_report.md](execution_report.md): quy trình chạy và giới hạn.
- [execution_github.json](execution_github.json), [execution_zip.json](execution_zip.json): số cell, thời lượng, lỗi.
- [automated_checks.json](automated_checks.json): kiểm tra cuối PDF/notebook/code.
- [pdf_review.md](pdf_review.md): build, render và kiểm tra bằng mắt.
- [editorial_review.md](editorial_review.md): biên tập thuật ngữ và hình thức lời giải.
- [math_audit.json](math_audit.json): 18 phép tính minh họa được kiểm tra.
- [source_discrepancies.md](source_discrepancies.md): khác biệt và hiệu chỉnh giữa nguồn.
- [web_sources.md](web_sources.md): trang tài liệu chính thức đã đối chiếu.

Ảnh render toàn bộ nằm local ở rendered, contact sheets ở contact_sheets. Những ảnh này không phải nguồn của PDF và không cần để build lại; gói ZIP giữ contact sheets, repository chỉ cần báo cáo. Không xem việc chạy được trên Windows là đã thử trực tiếp runtime Colab.
''')
write('outputs/README.md','''# Kết quả sinh từ notebook

`tables` chứa CSV thống kê, kiểm toán và các metric; `figures` chứa PDF vector/PNG của 10 biểu đồ; `run_summary.json` ghi môi trường, commit, thời điểm và dữ liệu của lần chạy cuối.

Giá trị tiền dùng đơn vị nguồn, không phải quy đổi sang VND. Các bảng `_test` phản ánh holdout đã mô tả, không phải score cho mọi thị trường. Các bảng outlier đếm cảnh báo chứ không có nhãn đúng/sai. Thời gian chạy phụ thuộc môi trường; CV SD không là khoảng tin cậy độc lập. Dữ liệu toy/benchmark và thực tế được phân biệt trong notebook.
''')
stats=f"**Bản bàn giao:** {check['pdf_pages']} trang PDF, {check['chapters']} chương, 33 bài thực hành/100 cell, 3 đề tổng ôn có lời giải; 10 biểu đồ có sẵn trong output notebook.\n\n"
for name in ['README.md','README_VI.md']:
 p=root/name;s=p.read_text(encoding='utf-8')
 if '**Bản bàn giao:**' in s:s=re.sub(r'\*\*Bản bàn giao:\*\*[^\n]*\n\n',stats,s)
 else:s=s.replace('## Mở nhanh',stats+'## Mở nhanh')
 p.write_text(s,encoding='utf-8')
write('PROGRESS.md','''# Tiến độ bàn giao

- Đã kiểm kê 8 PDF nguồn và bộ dữ liệu public; lập ma trận nội dung và ghi khác biệt phiên bản.
- Đã biên soạn LaTeX/PDF, sổ tay API, nghiên cứu tình huống, đề trắc nghiệm/tự luận và lời giải.
- Đã chạy notebook standard từ kernel/thư mục sạch với dữ liệu tải GitHub và ZIP; đủ 33 code cell, không exception.
- Đã kiểm tra số học, log LaTeX, render mọi trang và rà bằng mắt.
- Đã biên tập thuật ngữ tiếng Việt và viết lại phần lời giải theo hướng dẫn cuối của người học.
- Đang đóng gói và đồng bộ repository đã được người học chỉ định. Xem báo cáo cho các giới hạn Colab/Drive và biến thể chỉ trình bày nguyên lý.
''')
print('Final docs created; images embedded:',images,'PDF pages',check['pdf_pages'])
