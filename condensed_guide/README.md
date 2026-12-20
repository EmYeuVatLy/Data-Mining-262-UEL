# Bản ôn tập hợp nhất Khai phá dữ liệu BMA4002

**Bản rà soát v2: 75 trang, 19 chương.** Đã đối chiếu 276 trang trong sáu tệp slide, đề cương và 70 mục lý thuyết chính trong 13 chương giáo trình. Bổ sung những mục thiếu của bản 59 trang, giải nghĩa ký hiệu và các bước tính. Đây là bản nên dùng để ôn theo chủ đề; hai sổ tay 14 trang phục vụ tra nhanh.

- [Xem PDF](../pdf/Tong_on_co_dong_day_du_BMA4002_Ra_soat_v2.pdf) · [Tải PDF trực tiếp](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/pdf/Tong_on_co_dong_day_du_BMA4002_Ra_soat_v2.pdf).
- [Nguồn LaTeX tự chứa](latex/main.tex) · [Tải main.tex](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/condensed_guide/latex/main.tex).
- [Tải bộ PDF, nguồn và hướng dẫn (.zip)](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/downloads/Tong_on_hop_nhat_BMA4002_Ra_soat_v2.zip).
- [Mở notebook tổng hợp trên Colab](https://colab.research.google.com/github/EmYeuVatLy/Data-Mining-262-UEL/blob/main/colab/Data_Mining_Master_Colab.ipynb): 33 LAB/100 cell, dữ liệu công khai theo commit cố định.
- [Ma trận 35 nhóm nội dung](coverage.csv) · [Báo cáo kiểm tra](validation/REVIEW.md).
- [Từng trang slide](slide_page_audit.csv) · [Từng mục giáo trình](book_section_audit.csv) · [Yêu cầu đề cương](syllabus_audit.csv).

## Nội dung và cách sử dụng

Chương 1–5 trình bày KDD, nền toán, thống kê, khoảng cách, entropy/copula, Python và tiền xử lý/PCA. Chương 6–11 bao gồm kho dữ liệu/AOI/cube, luật kết hợp, cây/Bayes/hệ luật, các mô hình phân loại nâng cao, hồi quy và đánh giá. Chương 12–16 trình bày các họ phân cụm, ngoại lệ, dữ liệu phức tạp và thực hành có trách nhiệm. Chương 17 giải thích thư viện và ba ví dụ mã có thể chạy độc lập; Chương 18 có 12 câu trắc nghiệm phân tích từng phương án và 3 bài tự luận giải đầy đủ. Chương 19 cung cấp bảng chọn phương pháp, thuật ngữ, điều chỉnh cách đọc slide và đối chiếu nguồn.

Bản v2 bổ sung skewness/kurtosis, các biểu đồ còn thiếu, chi-bình phương/Cramér V, thiết kế logic/vật lý kho, mẫu hiếm/âm, gain ratio và ví dụ Bayes từ slide, Poisson/Tobit/robust/PCR/FE/RE/phân vị, đánh giá cụm, DENCLUE, spectral/biclustering và LOF có đủ bước. `notation.md` giải thích ký hiệu chung; đầu các chương toán/thuật toán có ký hiệu theo ngữ cảnh. Danh sách mã 33 LAB, các bảng/hình kết quả dài và ba đề cũ được dẫn sang bản đầy đủ/notebook. Phương pháp nâng cao được ghi rõ mức nguyên lý/tổng quan; không hàm ý đã triển khai mọi biến thể hoặc tái hiện mọi bài tập/chứng minh của sách 740 trang. Mục lục in theo chương, bookmark PDF có các mục chi tiết.

## Biên dịch LaTeX

Mở `latex/main.tex`, chọn **XeLaTeX**, biên dịch ba lần để cập nhật mục lục và liên kết. Nguồn tự chứa, không cần ảnh ngoài, BibTeX hoặc Biber. Trên Windows có thể chạy:

```powershell
powershell -ExecutionPolicy Bypass -File .\latex\build.ps1
```

Kết quả ở `latex/main.pdf`. Có thể đưa riêng `main.tex` lên Overleaf và chọn XeLaTeX. Máy hiện tại dùng Times New Roman, Arial, Consolas; nguồn có phương án dự phòng TeX Gyre và Latin Modern nếu thiếu các font này. Bản dự phòng trên Overleaf chưa được thực thi riêng.

## Chỉnh nội dung và chạy code

`content/` chứa 19 chương; `additions/` chứa các ví dụ; `review_additions/` chứa nội dung bổ sung sau đối chiếu nguồn. `preface.md`, `notation.md` và `notation_by_chapter.json` chứa hướng dẫn/ký hiệu. `combined.md` là bản ghép được tạo lại. Muốn chỉnh Markdown rồi tạo lại LaTeX, chạy từ thư mục gốc của gói:

```powershell
python tools/build_condensed_guide.py --compile
python tools/check_condensed_guide.py
```

Hai lệnh này cần cài cả `requirements-dev.txt` và `condensed_guide/requirements-examples.txt`, cùng XeLaTeX. Để chỉ chạy ba ví dụ trong sách, cài `requirements-examples.txt`, rồi chạy riêng `code/01_pipeline.py`, `02_support.py` hoặc `03_dbscan.py`. Tệp `core_examples.py` gộp ba ví dụ và in kết quả JSON. Đoạn đếm tập con là đối chứng vét cạn; không gán tên Apriori cho đoạn chưa có bước tỉa.

## Bằng chứng kiểm tra

PDF đã được biên dịch ba lượt; render đủ 75 trang; kiểm tra lề, font nhúng, ký tự, liên kết và trang gần trống; xem toàn bộ qua ảnh tổng quan và các trang bảng/công thức/code ở độ phân giải đầy đủ. 107 phép kiểm tra số học và ba ví dụ mã độc lập đều chạy đạt. Hồ sơ ở `validation/`.

Nguồn `main.tex` lấy từ ZIP đã được biên dịch riêng trong thư mục mới qua ba lượt XeLaTeX; kết quả có cùng 75 trang và cùng văn bản với PDF bàn giao. Xem `validation/archived_source_rebuild.json`.

Notebook tổng hợp hiện có output từ kernel sạch trên Windows; lần sửa tài liệu này không thay code notebook. Link Colab mở notebook GitHub, không hàm ý đã kiểm tra trực tiếp runtime Colab hay lưu bản riêng vào Drive. Nguồn và giấy phép được ghi ở cuối PDF cùng `LICENSE.md` và `THIRD_PARTY_NOTICES.md` của gói.
