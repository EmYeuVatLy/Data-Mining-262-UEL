# Biên dịch giáo trình LaTeX

Mở thư mục latex, cài MiKTeX/TeX Live với XeLaTeX và các gói trong main.tex. Font chính Times New Roman, font sans Arial, code Consolas, đều có dấu tiếng Việt trên máy đã thử. Không phân phối các tệp font Windows. Trên Linux/macOS thiếu font, thay bằng bộ font đầy đủ tiếng Việt được cấp phép như Noto Serif/Noto Sans/Noto Sans Mono rồi kiểm tra lại PDF.

## Biên dịch trực tiếp nguồn đã bàn giao

```powershell
cd latex
.\build.ps1
```

Hoặc chạy `xelatex -interaction=nonstopmode -halt-on-error main.tex` ba lượt. Không cần shell-escape. Bibliography đang dùng natbib + thebibliography, nên không cần Biber cho cấu hình hiện tại. File references.bib là bản dữ liệu thư mục để tái sử dụng, không là nguồn bắt buộc của lệnh build này.

## Tạo lại từ nguồn biên soạn

Các file chapters, figures, code đủ build độc lập. Phần đề và lời giải có nguồn riêng tại tools/exam_mid.md, tools/exam_final_a.md, tools/exam_final_b.md; build_book.py tự ghép các tệp này trước khi tạo chương. Nếu muốn tái tạo từ Markdown và notebook generator, dùng Python với pypandoc_binary, pandas; chạy từ gốc gói `python tools/build_book.py --compile`. Script lấy kết quả outputs/tables và outputs/figures, không sửa output để tạo số đẹp. Chỉnh nguồn Markdown tại tools/book_part*.md, không chỉ sửa chương sinh tự động nếu còn muốn dùng lại generator.

Sau build, kiểm tra main.log, chạy lại tới khi mục lục/citation ổn định. Render toàn PDF và xem bảng/code dài, công thức, dấu tiếng Việt. File PDF giao ở ../pdf được sao chép từ chính build đã kiểm tra.
