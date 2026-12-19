from pathlib import Path
import re,subprocess,shutil,json,sys
import pypandoc

sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parents[1]
base=root/'short_guides'
PROTECTED=re.compile(r'(```[\s\S]*?```|`[^`\n]*`|\$\$[\s\S]*?\$\$|\$[^$\n]*\$|https?://\S+)')

def polish(text):
    parts=PROTECTED.split(text)
    for i in range(0,len(parts),2):
        s=parts[i]
        s=re.sub(r'([,;:])(?=[A-Za-zÀ-ỹ])',r'\1 ',s)
        s=re.sub(r'(?<=[a-zà-ỹ])(?=\d)', ' ',s)
        s=re.sub(r'(?<=\w)→(?=\w)',' → ',s)
        for a,b in {
          'SGD,same':'SGD, same', 'sgft_above':'sqft_above',
          'bản109trang':'bản 109 trang','tài liệu109trang':'tài liệu 109 trang',
          '3104 f 0 c':'3104f0c', '3 rd ed.':'ấn bản thứ ba',
          'mean3.5':'mean 3.5','median2.5':'median 2.5',
          'count≥2':'count ≥ 2','support.6':'support 0.6',
          'confidence.75':'confidence 0.75','lift.9375':'lift 0.9375',
          'confidence.8':'confidence 0.8','support(B).9':'support(B) 0.9',
          'nhị phân, y∈{-1,1}':'nhị phân, với nhãn -1 hoặc 1',
          'lời nguyền chiều cao':'lời nguyền số chiều',
          '**Chiều cao:**':'**Số chiều lớn:**',
          'MAE175':'MAE 175','L1từ':'L1 từ',
          'memory':'bộ nhớ','query':'điểm truy vấn',
        }.items():s=s.replace(a,b)
        parts[i]=s
    return ''.join(parts)

PREAMBLE=r'''\documentclass[11pt,a4paper,oneside]{article}
\usepackage{fontspec}
\setmainfont{Times New Roman}
\setsansfont{Arial}
\setmonofont{Consolas}[Scale=0.88]
\usepackage[top=1.65cm,bottom=1.65cm,left=1.7cm,right=1.7cm,headheight=14pt,headsep=0.38cm,footskip=0.7cm]{geometry}
\usepackage{amsmath,amssymb,graphicx,xcolor,booktabs,longtable,array,calc}
\usepackage{hyperref,bookmark,fancyhdr}
\newcounter{none}
\providecommand{\tightlist}{\setlength{\itemsep}{1pt}\setlength{\parskip}{0pt}}
\providecommand{\passthrough}[1]{#1}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\setlength{\emergencystretch}{2.5em}
\linespread{1.04}
\renewcommand{\contentsname}{Mục lục tra cứu}
\setcounter{tocdepth}{1}
\setcounter{secnumdepth}{2}
\hypersetup{colorlinks=true,linkcolor=blue!40!black,urlcolor=blue!40!black,bookmarksdepth=2,pdfauthor={Data Mining 262 UEL - tài liệu học tập}}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small BMA4002 / EMA4002 - KHAI PHÁ DỮ LIỆU}
\fancyhead[R]{\small SHORTLABEL}
\fancyfoot[C]{\thepage}
\makeatletter
\renewcommand\section{\@startsection{section}{1}{0pt}{-2.0ex plus -0.5ex minus -0.2ex}{0.8ex plus 0.2ex}{\normalfont\large\bfseries}}
\renewcommand\subsection{\@startsection{subsection}{2}{0pt}{-1.5ex plus -0.3ex minus -0.2ex}{0.6ex plus 0.2ex}{\normalfont\normalsize\bfseries}}
\makeatother
\begin{document}
\begin{center}
{\Large\bfseries DOCTITLE\par}
\vspace{0.35em}
{\normalsize BMA4002 / EMA4002 - bản học tập tự biên soạn\par}
\vspace{0.3em}
{\small DOCDESC\par}
\end{center}
\tableofcontents
\clearpage
'''

configs=[
 ('exam_reference','So_tay_tra_cuu_thi_BMA4002','SỔ TAY TRA CỨU KHI THI','Tra cứu công thức','Công thức, điều kiện áp dụng, bước giải và lỗi dễ nhầm.'),
 ('algorithm_summary','Tong_ket_thuat_toan_BMA4002','TỔNG KẾT THUẬT TOÁN KHAI PHÁ DỮ LIỆU','Thuật toán và ứng dụng','Nguyên lý, giải nghĩa, tham số, ứng dụng và giới hạn.')]
summary=[]
for source,stem,title,short,description in configs:
    directory=base/source;directory.mkdir(exist_ok=True)
    md=polish((base/f'{source}.md').read_text(encoding='utf-8'))
    (base/f'{source}.md').write_text(md,encoding='utf-8')
    # Đổi các ký hiệu toán hiếm ngoài công thức sang lệnh math có font phù hợp.
    pieces=PROTECTED.split(md)
    symbols={'∈':r'\ensuremath{\in}','⊆':r'\ensuremath{\subseteq}',
             '⊥':r'\ensuremath{\perp}','⊙':r'\ensuremath{\odot}',
             'Σ':r'\ensuremath{\Sigma}','∪':r'\ensuremath{\cup}',
             '∩':r'\ensuremath{\cap}','ᵀ':r'\ensuremath{^{T}}'}
    for i in range(0,len(pieces),2):
        for a,b in symbols.items():pieces[i]=pieces[i].replace(a,b)
    body=pypandoc.convert_text(''.join(pieces),'latex',format='markdown+tex_math_dollars',extra_args=['--wrap=none','--syntax-highlighting=none']).replace('\r\n','\n')
    pre=PREAMBLE.replace('SHORTLABEL',short).replace('DOCTITLE',title).replace('DOCDESC',description)
    text=pre+body+'\n'+r'\end{document}'+'\n'
    (directory/'main.tex').write_text(text,encoding='utf-8')
    (directory/'build.ps1').write_text('''$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
  for ($pass = 1; $pass -le 3; $pass++) {
    & xelatex -interaction=nonstopmode -halt-on-error main.tex
    if ($LASTEXITCODE -ne 0) { throw "XeLaTeX failed" }
  }
} finally { Pop-Location }
''',encoding='utf-8')
    for run in range(3):
        proc=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','main.tex'],cwd=directory,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (directory/f'build_{run+1}.txt').write_bytes(proc.stdout)
        if proc.returncode:
            print(proc.stdout.decode('utf-8',errors='replace')[-6000:]);raise SystemExit(proc.returncode)
    target=root/'pdf'/f'{stem}.pdf';shutil.copy2(directory/'main.pdf',target)
    summary.append({'source':source,'stem':stem,'words':len(md.split()),'title':title})
    print('Built',stem,flush=True)
(base/'build_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
