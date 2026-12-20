# Khai phá dữ liệu BMA4002: giáo trình và Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/EmYeuVatLy/Data-Mining-262-UEL/blob/main/colab/Data_Mining_Master_Colab.ipynb)

Tài liệu học tập tiếng Việt tự biên soạn, đối chiếu đề cương/slide người học cung cấp và Han, Kamber & Pei, *Data Mining: Concepts and Techniques*, third edition. Đây không phải giáo trình chính thức của UEL. Bao gồm lý thuyết, ví dụ tính tay, thuật toán từ NumPy, nghiên cứu tình huống và 3 đề ôn có lời giải.

**Bản bàn giao:** 109 trang PDF, 23 chương, 33 bài thực hành/100 cell, 3 đề tổng ôn có lời giải; 10 biểu đồ có sẵn trong output notebook.

## Mở nhanh

- [Chạy notebook trên Google Colab](https://colab.research.google.com/github/EmYeuVatLy/Data-Mining-262-UEL/blob/main/colab/Data_Mining_Master_Colab.ipynb). Runtime CPU → Run all. Mặc định tải dữ liệu public, không cần khóa API.
- [Đọc/tải PDF](pdf/Tong_on_Khai_pha_du_lieu_BMA4002.pdf).
- [Notebook có output đã chạy](colab/Data_Mining_Master_Colab.ipynb).
- [Mã nguồn LaTeX](latex/main.tex) và [cách build](latex/README.md).
- [Hướng dẫn Colab](colab/README.md), [hướng dẫn dữ liệu](data/README_DATA.md), [báo cáo kiểm tra](validation/README.md).

## Bản ôn tập hợp nhất — 75 trang (nên dùng để ôn)

**Bản rà soát v2:** 19 chương; đối chiếu 276 trang slide, 70 mục lý thuyết chính của giáo trình và đề cương. Bổ sung các mục thiếu ở bản 59 trang, giải nghĩa ký hiệu và bước tính; có 12 câu trắc nghiệm phân tích từng phương án, 3 bài tự luận giải đầy đủ.

|PDF|Nguồn LaTeX|Bộ tải xuống|Thực hành|
|---|---|---|---|
|[Xem](pdf/Tong_on_co_dong_day_du_BMA4002_Ra_soat_v2.pdf) · [Tải PDF](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/pdf/Tong_on_co_dong_day_du_BMA4002_Ra_soat_v2.pdf)|[main.tex](condensed_guide/latex/main.tex) · [Tải .tex](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/condensed_guide/latex/main.tex)|[PDF + LaTeX + README (.zip)](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/downloads/Tong_on_hop_nhat_BMA4002_Ra_soat_v2.zip)|[Mở Colab](https://colab.research.google.com/github/EmYeuVatLy/Data-Mining-262-UEL/blob/main/colab/Data_Mining_Master_Colab.ipynb)|

[Hướng dẫn sử dụng/biên dịch](condensed_guide/README.md) · [Ma trận nội dung](condensed_guide/coverage.csv) · [Kiểm tra nội dung và định dạng](condensed_guide/validation/REVIEW.md).

Đây là bản nên dùng để ôn theo nội dung học phần. [Đối chiếu từng trang slide](condensed_guide/slide_page_audit.csv) · [Đối chiếu từng mục giáo trình](condensed_guide/book_section_audit.csv). Các mục nâng cao được ghi mức nguyên lý/tổng quan; bản 109 trang tiếp tục cung cấp mã dài, kết quả thực nghiệm và ba đề mẫu. Hai sổ tay bên dưới dành cho tra nhanh.

## Hai bản tra nhanh bổ trợ: PDF và nguồn LaTeX

|Tài liệu|Nội dung|PDF|Nguồn LaTeX|
|---|---|---|---|
|Sổ tay tra cứu khi thi — 14 trang|19 chủ đề: công thức, điều kiện, bước giải và lỗi dễ nhầm|[Xem](pdf/So_tay_tra_cuu_thi_BMA4002.pdf) · [Tải PDF](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/pdf/So_tay_tra_cuu_thi_BMA4002.pdf)|[main.tex](short_guides/exam_reference/main.tex) · [Tải .tex](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/short_guides/exam_reference/main.tex)|
|Tổng kết thuật toán — 14 trang|46 mục chuyên đề: nguyên lý, tham số, ứng dụng và giới hạn|[Xem](pdf/Tong_ket_thuat_toan_BMA4002.pdf) · [Tải PDF](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/pdf/Tong_ket_thuat_toan_BMA4002.pdf)|[main.tex](short_guides/algorithm_summary/main.tex) · [Tải .tex](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/short_guides/algorithm_summary/main.tex)|

[**Tải trọn bộ hai bản: PDF + LaTeX + README (.zip)**](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/downloads/Bo_tom_tat_BMA4002.zip)

- [Hướng dẫn biên dịch LaTeX](short_guides/README.md). Mỗi `main.tex` tự chứa; dùng XeLaTeX, không cần ảnh ngoài.
- [Ma trận đối chiếu nội dung](short_guides/coverage_short_guides.csv) và [hồ sơ kiểm tra](short_guides/validation/REVIEW.md).
- [**Mở notebook tổng hợp trên Google Colab**](https://colab.research.google.com/github/EmYeuVatLy/Data-Mining-262-UEL/blob/main/colab/Data_Mining_Master_Colab.ipynb): 33 bài thực hành, 100 cell, có sẵn output và 10 biểu đồ. Runtime CPU → Run all; dữ liệu công khai được tải theo commit cố định.

Hai bản ngắn bổ sung cho giáo trình đầy đủ và notebook, không thay thế các lời giải dài hoặc triển khai thuật toán. Với link tải trực tiếp, nếu trình duyệt mở bản xem trước, dùng nút tải xuống của trình xem để lưu tệp.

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

Notebook tự chứa code; các script tools phục vụ tái tạo/bảo trì. Trước khi dùng script kiểm tra hoặc build, cài thêm `python -m pip install -r requirements-dev.txt`. `tools/execute_notebook.py github` chạy từ một thư mục mới và tải dữ liệu tại commit cố định. `python tools/execute_notebook.py zip` kiểm tra ZIP đi kèm. Output ở `outputs/tables`, `outputs/figures` và `outputs/run_summary.json`.

## Phạm vi và giới hạn

Notebook đã được thực thi bằng kernel Python sạch trên Windows, bao gồm luồng tải GitHub và ZIP local; xem log. Chưa xác nhận thực thi trực tiếp trên runtime Google Colab hoặc nhánh Google Drive mount. Link Colab mở notebook lưu trên GitHub, không hàm ý đã lưu bản riêng vào Drive của bạn. Google có thể yêu cầu đăng nhập để kết nối runtime/lưu bản sao.

Các ví dụ STING/CLIQUE/CHAMELEON và một số phương pháp lịch sử được giải thích ở mức nguyên lý, không giả danh cài đặt đầy đủ. Bản density-grid giáo dục, DNA tạo, fairness toy và các ví dụ cơ chế không là bằng chứng hiệu quả nghiệp vụ. Dữ liệu public chưa được xác minh nguồn thu thập ban đầu độc lập; mô hình không tạo kết luận nhân quả hay xác nhận gian lận.

## Nguồn và giấy phép

Dữ liệu học tập từ [Di Wu và cộng sự](https://github.com/diwucub/Data-Mining-with-Python), commit `3104f0c26666586356e4dbb5943be734c251c5c6`, README công bố [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Xem [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Nội dung mới trong gói được chia sẻ theo CC BY-NC-SA 4.0. Thư viện có giấy phép riêng. Không đưa các PDF sách/slide gốc lên repository.

Kiểm kê nguồn: [source_inventory.csv](source_inventory.csv); dữ liệu: [data_manifest.csv](data_manifest.csv); ánh xạ nội dung: [coverage_matrix.csv](coverage_matrix.csv). Ngày lập gói UTC: 2026-12-19.
