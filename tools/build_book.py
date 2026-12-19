from pathlib import Path
import json,re,subprocess,shutil,csv,sys
import pypandoc,pandas as pd
from compose_exams import compose
compose()
sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parents[1];tex=root/'latex'
def esc(s):
    return str(s).replace('\\',r'\textbackslash{}').replace('&',r'\&').replace('%',r'\%').replace('_',r'\_').replace('#',r'\#').replace('$',r'\$')
def convert(s):
    for symbol,latex in {'⊇':r'\ensuremath{\supseteq}','∪':r'\ensuremath{\cup}','∈':r'\ensuremath{\in}'}.items():s=s.replace(symbol,latex)
    s=s.replace('`3104f0c26666586356e4dbb5943be734c251c5c6`','`3104f0c`')
    return pypandoc.convert_text(s,'latex',format='markdown+tex_math_dollars',extra_args=['--natbib','--top-level-division=chapter','--wrap=none']).replace('\r\n','\n')
content='\n\n'.join((root/'tools'/p).read_text(encoding='utf-8') for p in ['book_part1.md','book_part2.md','book_part3.md','book_exams.md','book_api.md'])
content=content.replace('2.1037','1.88148')
converted=convert(content)
# Các files chương có thể chỉnh độc lập; script này là nguồn tạo tự động.
parts=re.split(r'(?=\\chapter\{)',converted)
inputs=[]
for index,part in enumerate(p for p in parts if p.strip()):
    name=f'chapter_{index:02d}.tex';(tex/'chapters'/name).write_text(part,encoding='utf-8');inputs.append(r'\input{chapters/'+name+'}')

case=r'''\chapter{Kết quả thực nghiệm và cách đọc}
Các bảng sau được sinh trực tiếp từ CSV do notebook thực thi, không nhập tay chỉ số. Chỉ số thời gian phụ thuộc máy và tải nền. Ba nghiên cứu tình huống dùng snapshot học tập, chưa xác minh đại diện thị trường. Số liệu về tiền giữ theo đơn vị nguồn.
'''
tables=[('spam_cv','Chọn mô hình spam bằng CV trên train'),('spam_test','Spam: test sau khi chọn mô hình'),('housing_test','Nhà ở: holdout theo thời gian'),('classification_comparison','Wine: so sánh có điều kiện theo cùng split'),('basket_runtime','Giỏ hàng: thời gian thực đo trên snapshot nhỏ'),('customer_k','Khách hàng: độ nhạy theo k'),('gmm_selection','GMM: tiêu chí thông tin'),('outlier_counts','Ngoại lệ: số cảnh báo, không có nhãn đúng/sai'),('time_cv','Doanh thu ngày: dự báo một bước so baseline')]
for fname,title in tables:
    f=root/'outputs/tables'/f'{fname}.csv'
    if not f.exists():raise FileNotFoundError(f)
    df=pd.read_csv(f)
    if 'seconds' in df:df=df.drop(columns='seconds') if len(df.columns)>5 else df
    if len(df.columns)>6:df=df.drop(columns=[c for c in ['n_train','n_test','roc_auc'] if c in df])
    case+='\n'+r'\section{'+esc(title)+'}\n'
    case+=r'\begin{center}\small'+'\n'+df.to_latex(index=False,float_format=lambda x:f'{x:.4f}',escape=True)+r'\end{center}'+'\n'
    if fname=='spam_test':case+='Dữ liệu đã loại trùng và nhãn mâu thuẫn. Holdout không giao nhau theo nội dung chuẩn hóa, nhưng chưa có timestamp/người gửi để kiểm tra domain shift. Precision/recall/F1 ở đây dành cho lớp spam.\n'
    if fname=='housing_test':case+='Ridge được chọn theo CV train; Forest-fixed là đối chứng định trước, không được tuning bằng test. Giữ giao dịch cuối mỗi id làm thay quần thể. R² và MAE chỉ áp cho holdout và vùng dữ liệu này.\n'
    if fname=='classification_comparison':case+='Bảng nhiều test score phục vụ minh họa, không tạo nhiều chứng cứ độc lập và không dùng để sửa tham số sau khi nhìn test. Chọn mô hình theo CV trước khi đọc test.\n'
    if fname=='outlier_counts':case+='Không có ground truth nên không có accuracy/F1. Contamination/nu là giả định ngưỡng, không chứng minh tỷ lệ bất thường thật.\n'
figs=[('salary_eda','Phân phối lương và khác biệt theo experience level'),('xor_training','Loss của mạng XOR giáo dục'),('spam_evaluation','Confusion matrix và precision-recall của spam'),('housing_residual','Residual giá nhà và dấu hiệu cần phân tích thêm'),('wine_pca','Phép chiếu PCA wine: mô tả, không dùng như test đánh giá'),('dbscan_moons','DBSCAN trên moons tạo để học'),('customer_dendrogram','Dendrogram của mẫu cố định 60 khách'),('temperature_outliers','Cảnh báo Isolation Forest: không phải nhãn lỗi đã xác nhận'),('digits_reconstruction','Ảnh digits gốc và tái tạo PCA'),('gaussian_copula','Gaussian copula mô phỏng: phân phối trên hình vuông đơn vị')]
for fn,caption in figs:
    p=root/'outputs/figures'/f'{fn}.pdf'
    if p.exists():
        shutil.copy2(p,tex/'figures'/p.name)
        case+=r'\begin{figure}[htbp]\centering\includegraphics[width=0.91\linewidth,height=0.43\textheight,keepaspectratio]{figures/'+p.name+'}\n'+r'\caption{'+esc(caption)+r'}\end{figure}'+'\n'
(tex/'chapters/results.tex').write_text(case,encoding='utf-8')
inputs.append(r'\input{chapters/results.tex}')

labs=json.loads((root/'tools/labs.json').read_text(encoding='utf-8'))
appendix=r'''\chapter{Thực hành Python đầy đủ và giải thích}
Chương này dùng chính code đã tạo notebook. Mỗi bài có mã LAB để tìm bằng Ctrl+F trong Colab. Bài sau có thể dùng biến/hàm ở bài trước: chạy theo thứ tự từ LAB-SETUP trong kernel sạch. Mã in trong sách không thay cho định dạng notebook và các output tương tác. Các dòng dài được ngắt hiển thị; không sao chép từ PDF nếu cần giữ chính xác khoảng trắng, hãy dùng notebook.
'''
for lab in labs:
    appendix+=r'\section{'+esc(lab['id']+' - '+lab['title'])+'}\n'+convert(lab['explanation']).replace(r'\label{theo-duxf5i-tux1eebng-nhuxf3m-lux1ec7nh}','')+'\n'
    import textwrap
    shown=[]
    for line in lab['code'].splitlines():
        shown.extend(textwrap.wrap(line,width=88,replace_whitespace=False,drop_whitespace=False,subsequent_indent='    [cont] ',break_long_words=True,break_on_hyphens=False) or [''])
    def code_escape(line):
        mapping={'\\':r'\textbackslash{}','{':r'\{','}':r'\}','_':r'\_','#':r'\#','%':r'\%','$':r'\$','&':r'\&','~':r'\textasciitilde{}','^':r'\textasciicircum{}',' ':r'\ '}
        return ''.join(mapping.get(ch,ch) for ch in line)
    printed='\n'.join(r'\noindent\hbox to \linewidth{\strut '+code_escape(line)+r'\hfil}\par' for line in shown)
    (tex/'code'/f'{lab["id"]}_print.tex').write_text(printed+'\n',encoding='utf-8')
    appendix+=r'\begingroup\codefont\parindent=0pt\parskip=0pt\ttfamily\input{code/'+lab['id']+'_print.tex}'+r'\endgroup'+'\n'
    appendix+=r'\subsection*{Đọc kết quả và giới hạn}'+'\n'+convert(lab['reading'])+'\n'
    # Chú giải thao tác cụ thể theo từng đoạn code thay vì sinh mô tả tên hàm chung.
    if lab['id']=='LAB-SPAM':appendix+=convert('''### Theo dõi từng nhóm lệnh

`str.lower` và thay regex chuẩn hóa key để phát hiện tin trùng, không phải toàn bộ tiền xử lý ngôn ngữ. `groupby(...).nunique` phát hiện một key mang nhiều Category; loại nhóm đó trước khi lấy bản đại diện. `train_test_split` trả index train/test; assertion kiểm tra không key nào ở cả hai phía. Dictionary choices định trước bốn baseline/ứng viên. Trong vòng lặp, vectorizer ở trong pipeline nên cross_val_score tạo vocabulary/IDF mới trong từng fold. Bảng CV chọn dòng đứng đầu theo F1 lớp spam; chỉ sau đó mới fit trên toàn train. `decision_function` cung cấp score xếp hạng SVM; không gọi nó là xác suất. Các metric test dùng cùng prediction/score đã cố định. DataFrame errors nối nội dung, nhãn thật, nhãn đoán theo vị trí mảng đã kiểm tra; lấy vài lỗi để đọc, không sửa nhãn chỉ vì model đoán khác.''')
    if lab['id']=='LAB-REG':appendix+=convert('''### Theo dõi từng nhóm lệnh

Parse date dùng format chính xác của snapshot. Sort rồi drop_duplicates keep=last tạo một dòng cho mỗi căn; cần nhớ quần thể đã thay đổi. Cut chọn theo các ngày unique, không theo index từng giao dịch để tránh cùng ngày xuyên split. Feature list được khai báo tường minh và không có price hoặc biến tạo từ price. Trong mỗi fold, các vị trí được suy ra từ tập ngày train/validation và kiểm tra strict ordering. Pipeline học median và scale bên trong fold. GridSearchCV chỉ nhận dữ liệu train và scoring âm MAE vì search tối đa score. Dòng `-search.best_score_` trả lại MAE dương. Forest không cần scale và đã được cố định từ đầu; việc score test tốt hơn Ridge không được dùng để mở tuning bằng test. Residual actual-predicted dương nghĩa model dự đoán thấp hơn thực tế; group_error giữ postcode như nhóm đánh giá, không lấy trung bình zipcode.''')
    if lab['id']=='LAB-FP':appendix+=convert('''### Theo dõi cấu trúc cây

FPNode giữ item, parent, count và dictionary children. Counter cộng trọng số từng transaction có deduplicate. Ordered lọc item không phổ biến và sắp bằng count giảm dần, tie theo tên để tái lập. Chèn node mới phải thêm vào header; node đã có chỉ tăng count. Khi mine, pattern là suffix hợp item đang xét. Với mỗi node header, đi parent tới root tạo prefix, gắn count của node đang xét, không count parent. Conditional base rỗng thì không đệ quy. Found ghi số đếm tuyệt đối để đối chiếu Apriori, khi chuyển thành support phải chia đúng n ban đầu.''')
    if lab['id']=='LAB-MLP':appendix+=convert('''### Theo dõi gradient

Params chứa W1,b1,W2,b2 với shape nhất quán. Forward tạo h=(4,3), p=(4,1). BCE lấy mean nên dz chia 4 đúng một lần; không chia thêm ở từng matrix gradient. Bias gradient sum theo axis=0 và keepdims để giữ (1,h)/(1,1). Khi kiểm tra đạo hàm, lưu old, perturb cộng/trừ, rồi khôi phục để không làm các phép kiểm tra sau lệch điểm. Vòng train tạo list parameters mới theo cùng thứ tự với gradients. Assertion XOR so nhãn trên chính bốn điểm train, vì vậy không là một đánh giá test.''')
appendix=re.sub(r'\\label\{[^}]+\}','',appendix)
(tex/'chapters/labs.tex').write_text(appendix,encoding='utf-8');inputs.append(r'\input{chapters/labs.tex}')
coverage=pd.read_csv(root/'coverage_matrix.csv')
coverage_tex=r'\chapter{Đối chiếu nguồn và phạm vi triển khai}'+'\n'
coverage_tex+='Vị trí dưới đây dùng trang PDF, không phải số trang in. Cột chương chỉ phần lý thuyết; mã LAB dẫn tới thực hành trong notebook. Các nhãn minh họa nguyên lý không có nghĩa đã triển khai mọi biến thể lịch sử.\n'
coverage_tex+=r'\begin{longtable}{p{.43\linewidth}p{.31\linewidth}p{.18\linewidth}}\toprule Chủ đề & Nguồn / trang PDF & Chương, LAB \\\midrule\endhead'+'\n'
for row in coverage.to_dict('records'):
    coverage_tex+=esc(row['topic'])+' & '+esc(row['source_pdf_pages_or_section'])+' & '+esc(str(row['chapter']))+r'\newline '+esc(row['lab']).replace(';',r'\newline ')+' \\\\ \n'
coverage_tex+=r'\bottomrule\end{longtable}'+'\n'
coverage_tex+='Star-Cubing, MultiWay, STING, CLIQUE, CHAMELEON, CLARA/CLARANS, các biến thể CBA/CMAR/CPAR, active/transfer learning được trình bày về nguyên lý và giới hạn. Các ví dụ BUC-style, density-grid, rule toy và self-training chỉ kiểm tra cơ chế đã nêu, không thay toàn bộ phương pháp gốc.\n'
(tex/'chapters/coverage.tex').write_text(coverage_tex,encoding='utf-8');inputs.append(r'\input{chapters/coverage.tex}')

preamble=r'''\documentclass[11pt,a4paper,oneside]{book}
\usepackage{fontspec}
\setmainfont{Times New Roman}
\setsansfont{Arial}
\setmonofont{Consolas}
\usepackage[margin=2.25cm,headheight=15pt]{geometry}
\usepackage{amsmath,amssymb,graphicx,xcolor,booktabs,longtable,array,calc}
\newcommand{\codefont}{\fontsize{9}{11}\selectfont}
\usepackage[authoryear,round]{natbib}
\usepackage{hyperref,bookmark,fancyhdr}
\newcounter{none}
\renewcommand{\texttt}[1]{{\ttfamily\small #1}}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,urlcolor=blue!55!black,citecolor=blue!40!black,pdftitle={Tổng ôn Khai phá dữ liệu BMA4002},pdfauthor={Tài liệu học tập tự biên soạn}}
\providecommand{\tightlist}{\setlength{\itemsep}{2pt}\setlength{\parskip}{0pt}}
\setlength{\parindent}{1.2em}
\setlength{\parskip}{4pt}
\linespread{1.10}
\setlength{\emergencystretch}{3em}
\renewcommand{\chaptername}{Chương}
\renewcommand{\contentsname}{Mục lục}
\renewcommand{\listfigurename}{Danh mục hình}
\renewcommand{\listtablename}{Danh mục bảng}
\renewcommand{\figurename}{Hình}
\renewcommand{\tablename}{Bảng}
\renewcommand{\bibname}{Tài liệu tham khảo}
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\small KHAI PHÁ DỮ LIỆU - BMA4002}\fancyhead[R]{\small Tài liệu tổng ôn}\fancyfoot[C]{\thepage}
\setcounter{tocdepth}{1}
\setcounter{secnumdepth}{2}
\begin{document}
\frontmatter
\begin{titlepage}
\centering
{\large TÀI LIỆU HỌC TẬP TIẾNG VIỆT\par}
\vspace{2.8cm}
{\Huge\bfseries KHAI PHÁ DỮ LIỆU\par}
\vspace{0.6cm}
{\LARGE Tổng ôn lý thuyết và thực hành Python\par}
\vspace{0.8cm}
{\Large BMA4002 / EMA4002\par}
\vspace{1.8cm}
\begin{minipage}{0.84\textwidth}
\large Từ định nghĩa và phép tính tay đến thuật toán tự cài, pipeline chống rò rỉ dữ liệu, đánh giá và nghiên cứu tình huống.\par
\vspace{0.5cm}
Đối chiếu đề cương, slide và \textit{Data Mining: Concepts and Techniques}, third edition. Kèm notebook tổng hợp mở bằng Google Colab.\par
\end{minipage}
\vfill
{\large Bản tự biên soạn để học tập - không phải giáo trình chính thức của UEL\par}
\vspace{0.4cm}
{\normalsize Mã nguồn, notebook và hướng dẫn: \url{https://github.com/EmYeuVatLy/Data-Mining-262-UEL}\par}
\end{titlepage}
\tableofcontents
\listoffigures
\mainmatter
'''
bibliography=r'''\backmatter
\begin{thebibliography}{20}
\bibitem[Han et al.(2012)]{han} Han, J., Kamber, M., \& Pei, J. (2012, copyright của bản PDF cung cấp). \textit{Data mining: Concepts and techniques} (3rd ed.). Morgan Kaufmann. ISBN 978-0-12-381479-1. Tên tệp và dữ liệu thư mục có mốc 2011; xem ghi chú phiên bản.
\bibitem[UEL(2026a)]{syllabus} Trường Đại học Kinh tế - Luật. (2026). \textit{Đề cương Khai phá dữ liệu, BMA4002/EMA4002, bản ký 08/2026}. Tài liệu học phần người học cung cấp, 18 trang PDF.
\bibitem[Lê Thanh Hoa(2026)]{slides} Lê Thanh Hoa. (2026). \textit{Khai phá dữ liệu, Chương 1-5}. Khoa Toán Kinh tế, Trường Đại học Kinh tế - Luật. Slide người học cung cấp. Số trang PDF lần lượt 36, 32, 46, 80, 38.
\bibitem[UEL(2026b)]{intro} Khoa Toán Kinh tế, Trường Đại học Kinh tế - Luật. (2026). \textit{BMA4002, Chương 1: Giới thiệu về khai phá dữ liệu}. Slide bổ sung 44 trang PDF. Không suy đoán tác giả cá nhân khi nguồn chưa ghi rõ.
\bibitem[Wu(n.d.)]{wu} Wu, D., và những người đóng góp. (n.d.). \textit{Data-Mining-with-Python} [Mã nguồn và dữ liệu học tập]. GitHub. Commit 3104f0c26666586356e4dbb5943be734c251c5c6. \url{https://github.com/diwucub/Data-Mining-with-Python}. Giấy phép theo README: CC BY-NC-SA 4.0.
\bibitem[scikit-learn developers(n.d.)]{sklearn} scikit-learn developers. (n.d.). \textit{User guide; common pitfalls; model selection; clustering; outlier detection}. \url{https://scikit-learn.org/stable/user_guide.html}. Xem phiên bản môi trường đã thử trong gói bàn giao.
\bibitem[pandas developers(n.d.)]{pandas} pandas developers. (n.d.). \textit{Merge, join, concatenate and compare}. \url{https://pandas.pydata.org/docs/user_guide/merging.html}.
\bibitem[NumPy developers(n.d.)]{numpy} NumPy developers. (n.d.). \textit{Broadcasting}. \url{https://numpy.org/doc/stable/user/basics.broadcasting.html}.
\bibitem[Raschka and contributors(n.d.)]{mlxtend} Raschka, S., và những người đóng góp. (n.d.). \textit{mlxtend: Frequent patterns, FP-growth and association rules}. \url{https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/fpgrowth/}. Notebook dùng mlxtend 0.23.4.
\bibitem[SciPy developers(n.d.)]{scipy} SciPy developers. (n.d.). \textit{SciPy reference guide}. \url{https://docs.scipy.org/doc/scipy/reference/}.
\bibitem[Matplotlib developers(n.d.)]{matplotlib} Matplotlib developers. (n.d.). \textit{Matplotlib documentation}. \url{https://matplotlib.org/stable/users/index.html}.
\bibitem[seaborn developers(n.d.)]{seaborn} seaborn developers. (n.d.). \textit{Seaborn tutorial}. \url{https://seaborn.pydata.org/tutorial.html}.
\bibitem[NetworkX developers(n.d.)]{networkx} NetworkX developers. (n.d.). \textit{NetworkX documentation}. \url{https://networkx.org/documentation/stable/}.
\end{thebibliography}
\end{document}
'''
(tex/'main.tex').write_text(preamble+'\n'.join(inputs)+'\n'+bibliography,encoding='utf-8')
print('Chapters',len(inputs),'labs',len(labs),'source words',len(content.split()))
if '--compile' in sys.argv:
    for run in range(3):
        proc=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','-enable-installer','main.tex'],cwd=tex,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (root/f'validation/latex_pass_{run+1}.txt').write_bytes(proc.stdout)
        print('LaTeX pass',run+1,proc.returncode,flush=True)
        if proc.returncode:print(proc.stdout.decode('utf-8',errors='replace')[-5000:]);raise SystemExit(proc.returncode)
    shutil.copy2(tex/'main.pdf',root/'pdf/Tong_on_Khai_pha_du_lieu_BMA4002.pdf')
