from pathlib import Path
import shutil,subprocess,re,hashlib,json

root=Path(__file__).resolve().parents[1]
checkout=root.parent/'github-release'
assert (checkout/'.git').is_dir()
assert not subprocess.check_output(['git','status','--porcelain'],cwd=checkout,text=True).strip(),'Review checkout changes before preparing release'
base='https://github.com/EmYeuVatLy/Data-Mining-262-UEL'
raw='https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main'
colab='https://colab.research.google.com/github/EmYeuVatLy/Data-Mining-262-UEL/blob/main/colab/Data_Mining_Master_Colab.ipynb'
files=[
 'pdf/So_tay_tra_cuu_thi_BMA4002.pdf',
 'pdf/Tong_ket_thuat_toan_BMA4002.pdf',
 'short_guides/README.md',
 'short_guides/exam_reference.md',
 'short_guides/algorithm_summary.md',
 'short_guides/exam_reference/main.tex',
 'short_guides/exam_reference/build.ps1',
 'short_guides/algorithm_summary/main.tex',
 'short_guides/algorithm_summary/build.ps1',
 'short_guides/coverage_short_guides.csv',
 'short_guides/build_summary.json',
 'short_guides/validation/checks.json',
 'short_guides/validation/REVIEW.md',
 'short_guides/validation/snippet_check.json',
 'tools/build_short_guides.py',
 'tools/check_short_guides.py',
 'tools/edit_short_guides.py',
 'tools/prepare_github_guides.py',
]
for rel in files:
    src=root/rel;dest=checkout/rel
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(src,dest)
download=checkout/'downloads/Bo_tom_tat_BMA4002.zip'
download.parent.mkdir(parents=True,exist_ok=True)
shutil.copy2(root.parent/'Bo_tom_tat_BMA4002.zip',download)

section=f'''## Hai bản tóm tắt: PDF và nguồn LaTeX

|Tài liệu|Nội dung|PDF|Nguồn LaTeX|
|---|---|---|---|
|Sổ tay tra cứu khi thi — 14 trang|19 chủ đề: công thức, điều kiện, bước giải và lỗi dễ nhầm|[Xem](pdf/So_tay_tra_cuu_thi_BMA4002.pdf) · [Tải PDF]({raw}/pdf/So_tay_tra_cuu_thi_BMA4002.pdf)|[main.tex](short_guides/exam_reference/main.tex) · [Tải .tex]({raw}/short_guides/exam_reference/main.tex)|
|Tổng kết thuật toán — 14 trang|46 mục chuyên đề: nguyên lý, tham số, ứng dụng và giới hạn|[Xem](pdf/Tong_ket_thuat_toan_BMA4002.pdf) · [Tải PDF]({raw}/pdf/Tong_ket_thuat_toan_BMA4002.pdf)|[main.tex](short_guides/algorithm_summary/main.tex) · [Tải .tex]({raw}/short_guides/algorithm_summary/main.tex)|

[**Tải trọn bộ hai bản: PDF + LaTeX + README (.zip)**]({raw}/downloads/Bo_tom_tat_BMA4002.zip)

- [Hướng dẫn biên dịch LaTeX](short_guides/README.md). Mỗi `main.tex` tự chứa; dùng XeLaTeX, không cần ảnh ngoài.
- [Ma trận đối chiếu nội dung](short_guides/coverage_short_guides.csv) và [hồ sơ kiểm tra](short_guides/validation/REVIEW.md).
- [**Mở notebook tổng hợp trên Google Colab**]({colab}): 33 bài thực hành, 100 cell, có sẵn output và 10 biểu đồ. Runtime CPU → Run all; dữ liệu công khai được tải theo commit cố định.

Hai bản ngắn bổ sung cho giáo trình đầy đủ và notebook, không thay thế các lời giải dài hoặc triển khai thuật toán. Với link tải trực tiếp, nếu trình duyệt mở bản xem trước, dùng nút tải xuống của trình xem để lưu tệp.

'''
for name in ['README.md','README_VI.md']:
    p=checkout/name;s=p.read_text(encoding='utf-8')
    if '## Hai bản tóm tắt' in s:
        s=re.sub(r'## Hai bản tóm tắt[^\n]*\n[\s\S]*?(?=\n## |\Z)',section.rstrip()+'\n',s,count=1)
    else:s=s.replace('## Học theo trình tự',section+'## Học theo trình tự')
    p.write_text(s,encoding='utf-8')

short=checkout/'short_guides/README.md'
s=short.read_text(encoding='utf-8')
s=s.replace('## Mã nguồn LaTeX',f'[Tải gói PDF, LaTeX và hướng dẫn (.zip)]({raw}/downloads/Bo_tom_tat_BMA4002.zip).\n\n## Mã nguồn LaTeX')
short.write_text(s,encoding='utf-8')
report={'prepared_files':files+['downloads/Bo_tom_tat_BMA4002.zip','README.md','README_VI.md'],
 'sha256':{rel:hashlib.sha256((checkout/rel).read_bytes()).hexdigest() for rel in files if rel.endswith('.pdf')},
 'colab_url':colab,'repository':base}
(root/'validation/github_guides_prepared.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared summary PDFs, LaTeX sources, ZIP, README and supporting files:',len(report['prepared_files']))
