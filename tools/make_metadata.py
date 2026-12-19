from pathlib import Path
import csv,json,zipfile,re,datetime,subprocess
import nbformat,pymupdf
root=Path(__file__).resolve().parents[1]
url='https://github.com/EmYeuVatLy/Data-Mining-262-UEL'
colab='https://colab.research.google.com/github/EmYeuVatLy/Data-Mining-262-UEL/blob/main/colab/Data_Mining_Master_Colab.ipynb'
today=datetime.datetime.now(datetime.timezone.utc).date().isoformat()
def write(rel,text):
 p=root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
selected=['02 Data Manipulation/ds_salaries.csv','02 Data Manipulation/spamdata.csv','02 Data Manipulation/superstore.csv',
 '05 Data Preprocessing/data/House_Rent_Dataset.csv','07 Regression/kc_house_data.csv',
 '09 Frequent Patterns/bakery_data.csv','09 Frequent Patterns/Day1.xlsx','10 Outliers/Nov2Temp.csv']
repo=root.parent/'Data-Mining-with-Python'
with zipfile.ZipFile(root/'data/Data_Mining_Data.zip','w',zipfile.ZIP_DEFLATED) as z:
 for rel in selected:z.write(repo/rel,rel)
write('README_VI.md',f'''# Khai phá dữ liệu BMA4002: giáo trình và Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab})

Tài liệu học tập tiếng Việt tự biên soạn, đối chiếu đề cương/slide người học cung cấp và Han, Kamber & Pei, *Data Mining: Concepts and Techniques*, third edition. Đây không phải giáo trình chính thức của UEL. Bao gồm lý thuyết, ví dụ tính tay, thuật toán từ NumPy, nghiên cứu tình huống và 3 đề ôn có lời giải.

## Mở nhanh

- [Chạy notebook trên Google Colab]({colab}). Runtime CPU → Run all. Mặc định tải dữ liệu public, không cần khóa API.
- [Đọc/tải PDF](pdf/Tong_on_Khai_pha_du_lieu_BMA4002.pdf).
- [Notebook có output đã chạy](colab/Data_Mining_Master_Colab.ipynb).
- [Mã nguồn LaTeX](latex/main.tex) và [cách build](latex/README.md).
- [Hướng dẫn Colab](colab/README.md), [hướng dẫn dữ liệu](data/README_DATA.md), [báo cáo kiểm tra](validation/README.md).

## Học theo trình tự

1. Đọc KDD, đơn vị quan sát, xác suất, thống kê, khoảng cách và Python.
2. Chạy LAB-SETUP đến LAB-AOI để hiểu dữ liệu, pipeline và kho dữ liệu.
3. Học Apriori/FP-growth, cây/Bayes/MLP, phân loại spam, đánh giá và hồi quy nhà ở.
4. Học PCA, phân cụm, ngoại lệ, chuỗi, đồ thị, copula và thực hành có trách nhiệm.
5. Làm đề tự biên soạn trước khi xem lời giải, sau đó thử thay một giả định/thuật toán và giải thích kết quả.

Tìm mã LAB bằng Ctrl+F để đối chiếu PDF và notebook. Notebook dùng biến từ các bài trước, vì vậy lần đầu cần Run all, không chỉ chạy cell cuối. Các bảng/hình trong PDF được sinh từ output thật của notebook.

## Chạy local

Python đã kiểm tra: xem [environment-tested.txt](colab/environment-tested.txt). Cài phụ thuộc nếu thiếu:

```powershell
python -m pip install -r colab/requirements-colab.txt
```

Trong cell setup đổi `DATA_MODE` từ giá trị mặc định `github` sang `local` và đặt `DATA_ROOT` qua biến môi trường `DM_DATA_ROOT`, hoặc giữ github để tải public snapshot. Để chạy kiểm tra tự động trên Windows sau khi có thư mục sibling Data-Mining-with-Python:

```powershell
python tools/execute_notebook.py local
```

Notebook tự chứa code; các script tools phục vụ tái tạo/bảo trì. `tools/execute_notebook.py github` chạy từ một thư mục mới và tải dữ liệu tại commit cố định. `python tools/execute_notebook.py zip` kiểm tra ZIP đi kèm. Output ở `outputs/tables`, `outputs/figures` và `outputs/run_summary.json`.

## Phạm vi và giới hạn

Notebook đã được thực thi bằng kernel Python sạch trên Windows, bao gồm luồng tải GitHub và ZIP local; xem log. Chưa xác nhận thực thi trực tiếp trên runtime Google Colab hoặc nhánh Google Drive mount. Link Colab mở notebook lưu trên GitHub, không hàm ý đã lưu bản riêng vào Drive của bạn. Google có thể yêu cầu đăng nhập để kết nối runtime/lưu bản sao.

Các ví dụ STING/CLIQUE/CHAMELEON và một số phương pháp lịch sử được giải thích ở mức nguyên lý, không giả danh cài đặt đầy đủ. Bản density-grid giáo dục, DNA tạo, fairness toy và các ví dụ cơ chế không là bằng chứng hiệu quả nghiệp vụ. Dữ liệu public chưa được xác minh nguồn thu thập ban đầu độc lập; mô hình không tạo kết luận nhân quả hay xác nhận gian lận.

## Nguồn và giấy phép

Dữ liệu học tập từ [Di Wu và cộng sự](https://github.com/diwucub/Data-Mining-with-Python), commit `3104f0c26666586356e4dbb5943be734c251c5c6`, README công bố [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Xem [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Nội dung mới trong gói được chia sẻ theo CC BY-NC-SA 4.0. Thư viện có giấy phép riêng. Không đưa các PDF sách/slide gốc lên repository.

Kiểm kê nguồn: [source_inventory.csv](source_inventory.csv); dữ liệu: [data_manifest.csv](data_manifest.csv); ánh xạ nội dung: [coverage_matrix.csv](coverage_matrix.csv). Ngày lập gói UTC: {today}.
''')
write('README.md',(root/'README_VI.md').read_text(encoding='utf-8'))
write('colab/README.md',f'''# Hướng dẫn notebook Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({colab})

## Chạy lần đầu

1. Mở link, chọn Connect với runtime Python CPU. Có thể cần đăng nhập Google.
2. Đọc cell đầu. Giữ `DATA_MODE='github'` mặc định; notebook tải snapshot public đúng commit.
3. Runtime → Run all, cho phép thực thi notebook do bạn mở. Không cần API Twitter/Yahoo hay GPU.
4. Xem bảng/hình và phần giải thích ngay sau mỗi bài. Kết quả CSV/PDF/PNG được ghi vào `outputs`.
5. Nếu muốn lưu bản riêng, chọn File → Save a copy in Drive. Bản GitHub không tự ghi thay đổi vào Drive của bạn.

## Dữ liệu ZIP hoặc Drive

Đổi dòng `DATA_MODE=os.environ.get('DM_DATA_MODE','github')` thành `DATA_MODE='zip'` để chọn [Data_Mining_Data.zip](../data/Data_Mining_Data.zip). Chọn đúng một ZIP khi hộp upload hiện ra. Giải nén kiểm tra không có đường dẫn vượt thư mục. Không dùng Data_mining.zip chứa PDF thay cho ZIP dữ liệu này.

Với Drive, dùng `DATA_MODE='drive'`, cho phép mount theo giao diện Google và chỉnh `DATA_ROOT` tới thư mục của bạn, ví dụ `/content/drive/MyDrive/Data-Mining-with-Python`. Giữ nguyên cấu trúc thư mục và tên file. Nhánh Drive cần bạn cấp quyền; chưa được thử mount trong lần kiểm tra local.

Local Windows: `DATA_MODE='local'`, trước khi chạy đặt `os.environ['DM_DATA_ROOT']=r'D:\\UEL\\Data mining\\Data Mining 262 UEL\\Data-Mining-with-Python'` theo vị trí thực của bạn. Đường dẫn này chỉ dành local; Colab không nhìn thấy ổ D:.

## Tải output về máy

Sau Run all, thêm một cell:

```python
import shutil
from google.colab import files
shutil.make_archive('Data_Mining_Results','zip',OUT)
files.download('Data_Mining_Results.zip')
```

## Xử lý lỗi

- Thiếu file: đọc đường dẫn báo lỗi, xem DATA_ROOT và cấu trúc ZIP, không đổi dataset âm thầm.
- Lỗi thư viện: xem versions in ở setup, đối chiếu environment-tested.txt. Trong runtime mới cài bằng `%pip install -r ...` với file requirements đã tải; restart runtime nếu thay thư viện lõi đã import.
- Đứt mạng: dùng ZIP public đi kèm. Link dataset mặc định cố định theo commit, không bám main.
- Chạy cell cuối lỗi NameError: Runtime → Restart and run all vì bài dùng biến từ bài trước.
- Silhouette không tính được: có thể chỉ một cụm/toàn noise; code báo NaN có chủ đích, không gán score giả.

Chế độ `standard` thực thi đầy đủ các bài. `MODE='extended'` tăng số fold stratified CV từ 3 lên 5; chế độ extended chưa được công bố như đã nghiệm thu riêng. Không dùng kết quả nhỏ để quyết định nghiệp vụ hoặc tuning vô hạn trên test.
''')
write('data/README_DATA.md','''# Dữ liệu và provenance

`Data_Mining_Data.zip` chứa 8 tệp public chọn lọc từ repository Di Wu, giữ nguyên byte và đường dẫn tương đối. Dùng cho mọi bài cần dữ liệu ngoài benchmark. Không chứa PDF sách hoặc slide; đây không phải tệp Data_mining.zip người học cung cấp.

Nguồn: https://github.com/diwucub/Data-Mining-with-Python, commit 3104f0c26666586356e4dbb5943be734c251c5c6. README nguồn ghi CC BY-NC-SA 4.0. Tệp ZIP chỉ phục vụ học tập phi thương mại; nguồn gốc thu thập từng dataset chưa được xác minh độc lập. Xem data_manifest.csv để biết schema, số dòng, trùng và thiếu của toàn bộ bộ dữ liệu đã kiểm kê.

- spamdata: tin nhắn và nhãn ham/spam; có trùng, được kiểm soát trước split.
- superstore: dòng hàng giao dịch; không coi mỗi dòng là một khách/đơn duy nhất.
- kc_house_data: giao dịch nhà; có id lặp và ngày, bài học giữ giao dịch cuối mỗi id.
- House_Rent_Dataset: tin thuê nhà nhiều biến; không chứng minh đại diện thị trường.
- bakery_data: mỗi TransactionId là một giỏ, danh sách item nằm trong một chuỗi CSV.
- Nov2Temp: high/low không timestamp/đơn vị xác minh, chỉ dùng mô tả outlier.
- ds_salaries: minh họa bảng và EDA, không hướng dẫn mức lương hiện tại.
- Day1.xlsx: dữ liệu giao dịch bổ sung từ nguồn, chưa cần cho luồng chính.

Benchmark wine/digits được tải từ thư viện scikit-learn. Moons/blobs và các ví dụ Bayes/XOR/copula/chuỗi/fairness được tạo trong notebook, gắn nhãn rõ. Không có nguồn nhãn gian lận thật trong gói.
''')
write('latex/README.md','''# Biên dịch giáo trình LaTeX

Mở thư mục latex, cài MiKTeX/TeX Live với XeLaTeX và các gói trong main.tex. Font chính Times New Roman, font sans Arial, code Consolas, đều có dấu tiếng Việt trên máy đã thử. Không phân phối các tệp font Windows. Trên Linux/macOS thiếu font, thay bằng bộ font đầy đủ tiếng Việt được cấp phép như Noto Serif/Noto Sans/Noto Sans Mono rồi kiểm tra lại PDF.

## Biên dịch trực tiếp nguồn đã bàn giao

```powershell
cd latex
.\\build.ps1
```

Hoặc chạy `xelatex -interaction=nonstopmode -halt-on-error main.tex` ba lượt. Không cần shell-escape. Bibliography đang dùng natbib + thebibliography, nên không cần Biber cho cấu hình hiện tại. File references.bib là bản dữ liệu thư mục để tái sử dụng, không là nguồn bắt buộc của lệnh build này.

## Tạo lại từ nguồn biên soạn

Các file chapters, figures, code đủ build độc lập. Nếu muốn tái tạo từ Markdown và notebook generator, dùng Python với pypandoc_binary, pandas; chạy từ gốc gói `python tools/build_book.py --compile`. Script lấy kết quả outputs/tables và outputs/figures, không sửa output để tạo số đẹp. Chỉnh nguồn Markdown tại tools/book_part*.md, không chỉ sửa chương sinh tự động nếu còn muốn dùng lại generator.

Sau build, kiểm tra main.log, chạy lại tới khi mục lục/citation ổn định. Render toàn PDF và xem bảng/code dài, công thức, dấu tiếng Việt. File PDF giao ở ../pdf được sao chép từ chính build đã kiểm tra.
''')
write('latex/build.ps1', '''$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
  for ($pass = 1; $pass -le 3; $pass++) {
    & xelatex -interaction=nonstopmode -halt-on-error main.tex
    if ($LASTEXITCODE -ne 0) { throw "LaTeX failed, pass $pass" }
  }
  $dest = Join-Path $PSScriptRoot '..\\pdf\\Tong_on_Khai_pha_du_lieu_BMA4002.pdf'
  Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'main.pdf') -Destination $dest -Force
} finally { Pop-Location }
''')
write('latex/latexmkrc',"$pdf_mode = 5;\n$xelatex = 'xelatex -interaction=nonstopmode -halt-on-error %O %S';\n")
write('THIRD_PARTY_NOTICES.md','''# Nguồn, ghi công và giới hạn phân phối

1. Snapshot dữ liệu: Di Wu và cộng sự, Data-Mining-with-Python, https://github.com/diwucub/Data-Mining-with-Python, commit 3104f0c26666586356e4dbb5943be734c251c5c6. README nguồn công bố CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/. Dữ liệu được sao nguyên byte khi đưa vào ZIP; code giáo dục trong gói được viết mới và đối chiếu phương pháp, không giữ API cũ đã lỗi.
2. Sách Han, Kamber, Pei và slide/đề cương UEL chỉ là tài liệu tham khảo do người học cung cấp. Không đăng PDF gốc hoặc toàn văn trích xuất lên GitHub. Giáo trình mới diễn giải độc lập và ghi nguồn, không phải bản dịch toàn bộ sách.
3. Thư viện Python giữ giấy phép riêng (NumPy, pandas, SciPy, Matplotlib, Seaborn, scikit-learn, mlxtend, NetworkX, openpyxl, Jupyter). Không đóng gói thư viện hoặc font hệ điều hành vào ZIP bàn giao.
4. Nguồn và metadata gốc của từng dataset chưa được xác minh độc lập; không diễn giải việc hiện diện trên GitHub thành bảo đảm phù hợp mọi mục đích. Bản chia sẻ này phục vụ học tập phi thương mại.
''')
write('LICENSE.md','''# Giấy phép nội dung mới

Tài liệu tự biên soạn, notebook và code giáo dục mới trong gói này được chia sẻ theo Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/.

Khi sử dụng hoặc sửa đổi, ghi công dự án Data-Mining-262-UEL và các nguồn liên quan, đánh dấu thay đổi, dùng phi thương mại và chia sẻ nội dung phái sinh theo cùng giấy phép. Đây là thông báo giấy phép, không thay toàn văn điều khoản tại liên kết. Dữ liệu bên thứ ba, thư viện và tài liệu gốc theo quyền/giấy phép riêng; xem THIRD_PARTY_NOTICES.md.
''')
write('.gitignore','''__pycache__/
.ipynb_checkpoints/
.venv/
tmp/
latex/*.aux
latex/*.log
latex/*.out
latex/*.toc
latex/*.lof
latex/*.lot
latex/*.fls
latex/*.fdb_latexmk
latex/main.pdf
validation/failed_*.ipynb
validation/executed_zip.ipynb
validation/rendered/
validation/contact_sheets/
''')
nb=nbformat.read(root/'colab/Data_Mining_Master_Colab.ipynb',as_version=4)
versions=json.loads((root/'outputs/run_summary.json').read_text(encoding='utf-8'))
names={'sklearn':'scikit-learn'}
write('colab/environment-tested.txt','Python '+versions['python']+'\n'+'\n'.join(f'{names.get(k,k)}=={v}' for k,v in versions['versions'].items())+'\n')
write('colab/requirements-colab.txt','''numpy>=2.0,<3
pandas>=2.2,<4
scipy>=1.13,<2
scikit-learn>=1.6,<1.9
matplotlib>=3.8,<4
seaborn>=0.13,<0.14
mlxtend==0.23.4
openpyxl>=3.1,<4
networkx>=3.3,<4
''')
write('validation/source_discrepancies.md','''# Đối chiếu nguồn và cách xử lý

- Bản PDF sách có copyright ©2012, third edition; tên tệp chứa 2011, đề cương ghi 2023. Ghi rõ bản cung cấp, không tự nhận ấn bản 2023; trang PDF được dùng để tra nguồn.
- Các chương trong đề cương và slide chia khác nhau: warehouse ở Chương 2 đề cương nhưng Chương 3 bộ slide; luật kết hợp có trong đề cương và sách dù bộ slide không có một chương riêng. Đã tách các chủ đề thành chương học riêng.
- Chương 1 bổ sung có tình huống Saigon Bean giả định và nhắc file dữ liệu không có trong các thư mục được cung cấp. Không giả lập rồi gọi là dữ liệu gốc; dùng Superstore/bakery để thực hành và nói rõ nguồn khác.
- Quy tắc xóa missing theo <5% hay >50% trong slide là heuristic, không bảo đảm không bias; giáo trình giải thích MCAR/MAR/MNAR.
- Spearman công thức không ties cần điều kiện; dùng hạng và thư viện khi có ties.
- Entropy cao của thị phần không chứng minh cạnh tranh hoàn hảo; Pearson không cần normality chỉ để tính hệ số.
- Noise/outlier không đồng nhất lần lượt “luôn sai”/“luôn đúng”. Không suy gian lận từ anomaly score.
- Các notebook nguồn có đường dẫn /work, API Twitter/Yahoo, thư viện phụ thuộc cũ và URL thay đổi. Notebook mới dùng data resolver và snapshot, không đòi API trong Run all.
- STING/CLIQUE/CHAMELEON/Star-Cubing và một số biến thể lịch sử được trình bày lý thuyết; grid, BUC-style và associative classification giáo dục được ghi đúng phạm vi, không nhận là mọi tối ưu của bản gốc.
''')
write('validation/web_sources.md','# Tài liệu web đã đối chiếu\n\nNgày UTC: '+today+'\n\n'+'\n'.join('- '+u for u in [
 'https://scikit-learn.org/stable/common_pitfalls.html','https://scikit-learn.org/1.8/modules/clustering.html',
 'https://scikit-learn.org/1.8/modules/outlier_detection.html','https://numpy.org/doc/stable/user/basics.broadcasting.html',
 'https://pandas.pydata.org/docs/user_guide/merging.html','https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/fpgrowth/',
 'https://docs.scipy.org/doc/scipy/reference/','https://matplotlib.org/stable/users/index.html','https://seaborn.pydata.org/tutorial.html','https://networkx.org/documentation/stable/'])+'\n\nStable docs có thể mới hơn phiên bản chạy; phiên bản thực thi được ghi riêng.\n')

# Ánh xạ theo chủ đề, nguồn và trang PDF, gồm phạm vi triển khai minh bạch.
topics=[
 ('KDD; các loại dữ liệu; chức năng; hệ thống; ứng dụng; thách thức','S01:1-44; S03:1-36; S08:38-75',2,'LAB-KDD','Superstore','CLO1'),
 ('Thống kê mô tả; thang đo; trực quan','S04:3-13; S08:76-101',4,'LAB-PYTHON','ds_salaries','CLO1;CLO3'),
 ('Pearson; Spearman; khoảng cách; Jaccard; Gower','S04:14-17; S08:102-119',4,'LAB-DIST','Tạo để học','CLO1;CLO3'),
 ('Copula Gaussian; Clayton; Gumbel; phụ thuộc đuôi','S04:18-23',4,'LAB-COPULA','Mô phỏng','CLO1;CLO3'),
 ('Entropy; cross-entropy; KL; thị phần','S04:24-32',4,'LAB-COPULA','Tạo để học','CLO1;CLO3'),
 ('Làm sạch; missing; IQR; z-score; trùng; tích hợp','S05:3-19; S08:120-135',6,'LAB-PREP','House_Rent','CLO3'),
 ('Feature selection; PCA; SVD; rời rạc hóa; sampling; wavelet','S05:20-30; S08:136-161',6,'LAB-PCA','wine','CLO3'),
 ('Warehouse; star/snowflake; ETL; ROLAP/MOLAP; measures','S02:5-6; S05:31-46; S08:162-202',7,'LAB-OLAP','Superstore','CLO2;CLO3'),
 ('AOI; hierarchy; characterization; discrimination','S02:6; S08:203-223',7,'LAB-AOI','Superstore','CLO3'),
 ('Cube lattice; full/iceberg; BUC; MultiWay; Star-Cubing','S08:224-277',7,'LAB-ADVANCED','Tạo để học','CLO3'),
 ('Apriori; support; confidence; lift; leverage; conviction','S02:6; S08:280-315',8,'LAB-APR','Giỏ nhỏ;bakery','CLO2;CLO3'),
 ('FP-growth; FP-tree; conditional base; Eclat','S08:285-300',8,'LAB-FP;LAB-ADVANCED','Giỏ nhỏ;bakery','CLO2;CLO3'),
 ('Closed; maximal; multilevel; multidimensional; constraint patterns','S08:316-361',8,'LAB-APR','Giỏ nhỏ','CLO2'),
 ('Cây; entropy; Gini; gain; pruning; ID3/C4.5/CART','S06:12-28; S08:367-386',9,'LAB-TREE','wine','CLO2;CLO4'),
 ('Bayes; Gaussian; Multinomial; Bernoulli; smoothing','S06:29-37; S08:387-391',9,'LAB-BAYES','Tạo để học;spam','CLO2'),
 ('Rule covering; associative classification; CBA/CMAR/CPAR','S06:38-45; S08:392-400;452-458',9,'LAB-RULE','Tạo để học','CLO2'),
 ('Bayesian belief networks; factorization; inference','S06:60-66; S08:430-434',9,'LAB-BAYES','DAG tạo để học','CLO2'),
 ('Backpropagation; MLP; activation; gradient check','S06:67-71; S08:435-444',10,'LAB-MLP','XOR','CLO2'),
 ('SVM; margin; kernel; C; gamma','S06:72-76; S08:445-451',10,'LAB-CLASS','wine','CLO2;CLO4'),
 ('kNN; lazy learning; distances','S06:77-80; S08:459-462',10,'LAB-CLASS','wine','CLO2'),
 ('Bagging; forest; boosting; SGD; logistic','S06:55-59; S08:414-421',10,'LAB-CLASS','wine','CLO2;CLO4'),
 ('Semi-supervised; active; transfer','S08:463-479',10,'LAB-ADVANCED','wine tạo missing labels','CLO2'),
 ('Hồi quy tuyến tính/bội/phi tuyến; regularization; bias-variance','S02:7; repository:07 Regression',11,'LAB-REG;LAB-POLY','kc_house_data','CLO2;CLO4'),
 ('CV; tuning; nested; metric; calibration; thresholds','S06:46-54; S08:401-413',12,'LAB-EVAL','spam;wine','CLO4'),
 ('Phân hoạch; k-means; kmedoids/PAM; CLARA/CLARANS','S07:3-10; S08:480-493',13,'LAB-KMEANS;LAB-MEDOID','tiny;khách','CLO2;CLO4'),
 ('Phân cấp; linkage; BIRCH; CHAMELEON','S07:11-13; S08:494-507',13,'LAB-CLUSTER','khách','CLO2'),
 ('DBSCAN; OPTICS; density reachability','S07:14-16; S08:508-515',13,'LAB-DBSCAN','moons;khách','CLO2'),
 ('Grid; STING; CLIQUE; đánh giá clustering','S07:17-20; S08:516-531',14,'LAB-GRID','moons','CLO2;CLO4'),
 ('GMM; EM; fuzzy; high-dimensional; subspace','S07:21-24; S08:534-558',14,'LAB-CLUSTER;LAB-ADVANCED','khách;tạo để học','CLO2'),
 ('Graph clustering; constraints; must/cannot link; obstacles','S07:25-27; S08:559-577',14,'LAB-GRID;LAB-GRAPH','tiny;bakery','CLO2'),
 ('Global/contextual/collective outlier; statistical; proximity; subspace','S07:28-30; S08:580-620',15,'LAB-OUTLIER','Nov2Temp','CLO2;CLO4'),
 ('Time series; stream; sequential patterns','S02:7; S07:31; S08:622-629',16,'LAB-TIME;LAB-SEQUENCE','Superstore;chuỗi tạo','CLO2'),
 ('Text; web; graph; network; multimedia; bio; recommendation','S02:7-8; S07:32-38; S08:622-654',16,'LAB-GRAPH;LAB-SPAM','bakery;digits;spam','CLO2'),
 ('Fairness; privacy; drift; explanation; reproducibility','S01:34-44; S08:655-665',17,'LAB-RESP','toy;nhà','CLO4;CLO5'),
 ('Python; NumPy; pandas; Matplotlib; Seaborn; SciPy; APIs','repository:01-10',5,'LAB-PYTHON','ds_salaries','CLO3'),
]
rows=[]
for topic,source,ch,lab,data,clo in topics:
 scope='Thực hành chạy được + lý thuyết'
 if any(x in topic for x in ['STING','CHAMELEON','MultiWay','multilevel','Semi-supervised','wavelet']):scope+='; một số biến thể là lý thuyết/nguyên lý, xem scope_notes'
 rows.append(dict(topic=topic,source_pdf_pages_or_section=source,CLO=clo,level='Cốt lõi + mở rộng' if 'S0' in source else 'Bổ trợ thực hành',chapter=ch,lab=lab,data=data,implementation=scope,status='Notebook standard đã chạy; phần lý thuyết đã biên soạn',scope_notes='Không nhận bản grid là STING/CLIQUE; không nhận rule toy là CBA đầy đủ; active/transfer, wavelet và biến thể legacy chưa có thí nghiệm đầy đủ nếu không có lab tương ứng.'))
with (root/'coverage_matrix.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
# Tạo bib có thể tái sử dụng, main.tex hiện dùng bibliography tự chứa.
write('references.bib','''@book{han,
 author={Jiawei Han and Micheline Kamber and Jian Pei},
 title={Data Mining: Concepts and Techniques}, edition={3},
 year={2012}, publisher={Morgan Kaufmann}, isbn={9780123814791},
 note={Copyright year in supplied PDF; filename/catalog metadata also indicate 2011}
}
@misc{wu,
 author={Di Wu and contributors},title={Data-Mining-with-Python},
 url={https://github.com/diwucub/Data-Mining-with-Python},
 note={Snapshot 3104f0c26666586356e4dbb5943be734c251c5c6, CC BY-NC-SA 4.0}
}
''')
print('Metadata and README files written; coverage rows',len(rows))
