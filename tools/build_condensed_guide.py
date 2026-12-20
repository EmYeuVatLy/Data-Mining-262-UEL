from pathlib import Path
import csv, json, re, shutil, subprocess, sys
import pypandoc

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'condensed_guide'
LATEX = BASE / 'latex'
VALID = BASE / 'validation'
LATEX.mkdir(parents=True, exist_ok=True)
VALID.mkdir(parents=True, exist_ok=True)

PROTECTED = re.compile(r'(```[\s\S]*?```|`[^`\n]*`|\$\$[\s\S]*?\$\$|\$[^$\n]*\$|https?://\S+)')

def convert(md):
    parts = PROTECTED.split(md)
    symbols = {'⊇':r'\ensuremath{\supseteq}', '∪':r'\ensuremath{\cup}',
               '∈':r'\ensuremath{\in}', '⊆':r'\ensuremath{\subseteq}'}
    for i in range(0,len(parts),2):
        for a,b in symbols.items(): parts[i]=parts[i].replace(a,b)
    tex = pypandoc.convert_text(''.join(parts), 'latex',
        format='markdown+tex_math_dollars', extra_args=[
            '--natbib', '--top-level-division=chapter', '--wrap=none',
            '--syntax-highlighting=none']).replace('\r\n','\n')
    tex = tex.replace(r'\begin{verbatim}', r'\par\medskip\noindent\begin{minipage}{\linewidth}\small'+'\n'+r'\begin{verbatim}')
    tex = tex.replace(r'\end{verbatim}', r'\end{verbatim}'+'\n'+r'\end{minipage}\par\medskip')
    # Every Markdown table is short. Keep it together; only the generated
    # 35-row coverage table below is allowed to continue across pages.
    def small_table(match):
        table=match.group(0)
        table=table.replace(r'\begin{longtable}[]',r'\begin{tabular}')
        table=table.replace(r'\begin{longtable}',r'\begin{tabular}')
        table=table.replace(r'\end{longtable}',r'\end{tabular}')
        if r'\endhead' in table:
            head,rest=table.split(r'\endhead',1)
            if r'\endlastfoot' in rest:
                foot,data=rest.split(r'\endlastfoot',1)
                table=head+data.replace(r'\end{tabular}',foot+r'\end{tabular}')
            else: table=head+rest
        return '\\begin{center}\n'+table+'\n\\end{center}'
    tex=re.sub(r'\\begin\{longtable\}[\s\S]*?\\end\{longtable\}',small_table,tex)
    def mcq_block(match):
        return ('\\par\\medskip\\noindent\\begin{minipage}{\\linewidth}\n'
                +match.group(1).strip()+'\n\\end{minipage}\\par\\medskip\n')
    tex=re.sub(r'(\\textbf\{Câu \d+\.\}[\s\S]*?)(?=\\textbf\{Câu \d+\.\}|\\(?:section|chapter)\{)',mcq_block,tex)
    return tex

def esc(s):
    return ''.join({'&':r'\&','%':r'\%','_':r'\_','#':r'\#','$':r'\$'}.get(c,c) for c in str(s))

code = (BASE/'code/core_examples.py').read_text(encoding='utf-8')
code_blocks = {m.group(1):m.group(2).strip() for m in re.finditer(
    r'# EXAMPLE:(\w+)\n([\s\S]*?)# END:\1',code)}
imports={
    'PIPELINE': '''from sklearn.datasets import load_wine
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import (
    train_test_split, StratifiedKFold, GridSearchCV,
)
from sklearn.metrics import f1_score''',
    'SUPPORT': 'from itertools import combinations\nimport numpy as np',
    'DBSCAN': 'import numpy as np\nfrom sklearn.cluster import DBSCAN',
}
for index,key in enumerate(code_blocks,1):
    code_blocks[key]=imports[key]+'\n\n'+code_blocks[key]
    (BASE/'code'/f'{index:02d}_{key.lower()}.py').write_text(code_blocks[key]+'\n',encoding='utf-8',newline='\n')

notations=json.loads((BASE/'notation_by_chapter.json').read_text(encoding='utf-8'))
mds = []
for f in sorted((BASE/'content').glob('*.md')):
    number = int(f.name[:2])
    md = f.read_text(encoding='utf-8').strip()
    addition = BASE/'additions'/f'{number:02d}.md'
    if addition.exists(): md += '\n\n'+addition.read_text(encoding='utf-8').strip()
    reviewed = BASE/'review_additions'/f'{number:02d}.md'
    if reviewed.exists(): md += '\n\n'+reviewed.read_text(encoding='utf-8').strip()
    if str(number) in notations:
        title,rest=md.split('\n',1)
        md=title+'\n\n'+notations[str(number)]+'\n'+rest
    for key,value in code_blocks.items():
        md = md.replace(f'<!-- CODE:{key} -->', '```python\n'+value+'\n```')
    assert '<!-- CODE:' not in md
    mds.append(md)
body_md='\n\n'.join(mds)+'\n'
(BASE/'combined.md').write_text(body_md,encoding='utf-8',newline='\n')

with (ROOT/'coverage_matrix.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==35
new_chapters=[1,3,3,3,3,5,5,6,6,6,7,7,7,8,8,8,8,9,9,9,9,9,10,11,12,12,12,13,13,13,14,15,15,16,17]
short_names=[
    'KDD, chức năng, loại dữ liệu, kiến trúc hệ khai phá',
    'Thang đo, thống kê mô tả, biểu đồ',
    'Tương quan, khoảng cách, Gower và Jaccard',
    'Copula Gaussian, Clayton, Gumbel và đuôi',
    'Entropy, cross-entropy, KL và thị phần',
    'Làm sạch, thiếu, nhiễu, tích hợp dữ liệu',
    'Chọn đặc trưng, PCA/SVD, binning, wavelet',
    'Kho dữ liệu, schema, ETL, kiến trúc OLAP',
    'AOI, phân cấp, đặc trưng hóa, so sánh lớp',
    'Cube, iceberg, BUC, MultiWay, Star-Cubing',
    'Apriori và các độ đo luật kết hợp',
    'FP-tree/FP-growth, Eclat và cơ sở điều kiện',
    'Closed, maximal, đa mức, ràng buộc',
    'Cây, entropy/Gini/gain, ID3/C4.5/CART',
    'Naive Bayes, phân phối và làm trơn',
    'Hệ luật, covering, CBA/CMAR/CPAR',
    'Mạng Bayes, phân rã joint và suy luận',
    'MLP, activation, backprop và gradient',
    'SVM, margin, kernel, C và gamma',
    'kNN, lazy learning và khoảng cách',
    'Logistic, SGD, bagging, forest, boosting',
    'Bán giám sát, active và transfer learning',
    'Hồi quy, điều chuẩn, bias–variance, dự báo',
    'Chia tập, CV, chỉ số, ngưỡng, calibration',
    'k-means, PAM, CLARA, CLARANS',
    'Phân cấp, linkage, BIRCH, CHAMELEON',
    'DBSCAN, OPTICS, density reachability',
    'STING, CLIQUE, lưới và đánh giá cụm',
    'GMM/EM, fuzzy, số chiều và subspace',
    'Đồ thị, must/cannot-link, vật cản',
    'Các loại ngoại lệ, LOF, IF, One-Class SVM',
    'Chuỗi, dòng dữ liệu, mẫu tuần tự',
    'Văn bản, web, đồ thị, ảnh, sinh học, gợi ý',
    'Giải thích, fairness, privacy, drift, tái lập',
    'Python, NumPy/pandas, SciPy, đồ thị và API',
]
coverage_tex=r'\begin{longtable}{>{\raggedright\arraybackslash}p{.56\linewidth}>{\raggedright\arraybackslash}p{.10\linewidth}>{\raggedright\arraybackslash}p{.25\linewidth}}\toprule Chủ đề & Chương & Nguồn, trang PDF \\\midrule\endhead'+'\n'
coverage_rows=[]
for row,ch,title in zip(rows,new_chapters,short_names):
    source=row['source_pdf_pages_or_section']
    coverage_tex+=esc(title)+' & '+str(ch)+' & '+esc(source)+r' \\'+'\n'
    coverage_rows.append({'topic':row['topic'],'condensed_chapter':ch,
        'full_book_chapter':row['chapter'],'source_pdf_pages':source,'lab':row['lab']})
coverage_tex+=r'\bottomrule\end{longtable}'+'\n'
with (BASE/'coverage.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(coverage_rows[0]),lineterminator='\n');w.writeheader();w.writerows(coverage_rows)

bib_file=BASE/'bibliography.tex'
if not bib_file.exists():
    original=(ROOT/'latex/main.tex').read_text(encoding='utf-8')
    bib_file.write_text(original[original.index(r'\begin{thebibliography}'):original.index(r'\end{document}')].strip()+'\n',encoding='utf-8',newline='\n')

PREAMBLE=r'''\documentclass[11pt,a4paper,oneside]{book}
\usepackage{fontspec}
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\setmainfont{TeX Gyre Termes}}
\IfFontExistsTF{Arial}{\setsansfont{Arial}}{\setsansfont{TeX Gyre Heros}}
\IfFontExistsTF{Consolas}{\setmonofont{Consolas}[Scale=0.90]}{\setmonofont{Latin Modern Mono}[Scale=0.90]}
\usepackage[top=1.9cm,bottom=1.9cm,left=2cm,right=2cm,headheight=14pt,headsep=.45cm,footskip=.85cm]{geometry}
\usepackage{amsmath,amssymb,graphicx,xcolor,booktabs,longtable,array,calc}
\usepackage[authoryear,round]{natbib}
\usepackage{hyperref,bookmark,fancyhdr}
\newcounter{none}
\providecommand{\tightlist}{\setlength{\itemsep}{2pt}\setlength{\parskip}{1pt}}
\providecommand{\passthrough}[1]{#1}
\renewcommand{\texttt}[1]{{\ttfamily\small #1}}
\setlength{\parindent}{1.1em}
\setlength{\parskip}{3.5pt}
\setlength{\emergencystretch}{3em}
\linespread{1.06}
\renewcommand{\chaptername}{Chương}
\renewcommand{\contentsname}{Mục lục}
\renewcommand{\bibname}{Tài liệu tham khảo}
\renewcommand{\figurename}{Hình}
\renewcommand{\tablename}{Bảng}
\setcounter{tocdepth}{0}
\setcounter{secnumdepth}{1}
\hypersetup{colorlinks=true,linkcolor=blue!35!black,urlcolor=blue!45!black,citecolor=blue!35!black,bookmarksdepth=2,pdftitle={Tổng ôn cô đọng và đầy đủ BMA4002},pdfauthor={Data Mining 262 UEL - tài liệu học tập}}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small KHAI PHÁ DỮ LIỆU - BMA4002}
\fancyhead[R]{\small Bản ôn tập hợp nhất}
\fancyfoot[C]{\thepage}
\fancypagestyle{plain}{\fancyhf{}\fancyfoot[C]{\thepage}\renewcommand{\headrulewidth}{0pt}}
\makeatletter
\def\@makechapterhead#1{\vspace*{4pt}{\parindent\z@\raggedright\normalfont
\large\bfseries\chaptername\space\thechapter\par\nobreak\vspace{5pt}
\LARGE\bfseries #1\par\nobreak\vspace{16pt}}}
\def\@makeschapterhead#1{\vspace*{4pt}{\parindent\z@\raggedright\normalfont
\LARGE\bfseries #1\par\nobreak\vspace{16pt}}}
\makeatother
\begin{document}
\frontmatter
\begin{titlepage}
\centering
{\large TÀI LIỆU ÔN TẬP TIẾNG VIỆT\par}
\vspace{2.3cm}
{\Huge\bfseries KHAI PHÁ DỮ LIỆU\par}
\vspace{.65cm}
{\LARGE Tổng ôn cô đọng và đầy đủ\par}
\vspace{.65cm}
{\Large BMA4002 / EMA4002\par}
\vspace{1.4cm}
\begin{minipage}{.86\textwidth}
\large Bản hợp nhất để hiểu khái niệm, làm bài tính, theo dõi thuật toán và đọc code.\par
\vspace{.5cm}
Giữ các nhóm kiến thức của bản tổng ôn 109 trang; giải thích các bước thiết yếu và dẫn phần thực hành đầy đủ sang notebook.\par
\vspace{.5cm}
Đối chiếu đề cương, slide học phần và Han, Kamber, Pei, \textit{Data Mining: Concepts and Techniques}, ấn bản thứ ba.\par
\end{minipage}
\vfill
{\normalsize Tài liệu tự biên soạn phục vụ học tập; không phải giáo trình chính thức của UEL.\par}
\vspace{.4cm}
{\small \url{https://github.com/EmYeuVatLy/Data-Mining-262-UEL}\par}
\end{titlepage}
'''
tex=PREAMBLE+convert((BASE/'preface.md').read_text(encoding='utf-8')+'\n\n'+(BASE/'notation.md').read_text(encoding='utf-8'))
tex+=r'\tableofcontents'+'\n'+r'\mainmatter'+'\n'
tex+=convert(body_md)+coverage_tex
tex+=r'\backmatter'+'\n'+bib_file.read_text(encoding='utf-8')+'\n'+r'\end{document}'+'\n'
(LATEX/'main.tex').write_text(tex,encoding='utf-8',newline='\n')
if '--compile' in sys.argv:
    engine=shutil.which('xelatex') or str(Path.home()/'AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe')
    for i in range(1,4):
        p=subprocess.run([engine,'-interaction=nonstopmode','-halt-on-error','-enable-installer','main.tex'],cwd=LATEX,capture_output=True,text=True,encoding='utf-8',errors='replace')
        (VALID/f'latex_pass_{i}.txt').write_text(p.stdout+'\n'+p.stderr,encoding='utf-8')
        if p.returncode:
            print(p.stdout[-5500:]);raise SystemExit(p.returncode)
    target=ROOT/'pdf/Tong_on_co_dong_day_du_BMA4002_Ra_soat_v2.pdf'
    shutil.copy2(LATEX/'main.pdf',target)
    print('Built:',target)
print('Chapters:',len(mds),'coverage topics:',len(rows),'words:',len(body_md.split()))
