# Hai bản tóm tắt bổ sung BMA4002 / EMA4002

> Để ôn đầy đủ theo chủ đề, dùng [bản hợp nhất 75 trang](../condensed_guide/README.md). Hai bản trong thư mục này dành cho tra nhanh.


## Chọn bản cần đọc

- [Sổ tay tra cứu khi thi](../pdf/So_tay_tra_cuu_thi_BMA4002.pdf): cô đọng theo 19 chủ đề, ưu tiên công thức, điều kiện áp dụng, các bước giải, ví dụ số ngắn và những lỗi dễ nhầm. Có mẫu trình bày trắc nghiệm và tự luận, một mẫu pipeline Python ngắn; không in lại toàn bộ notebook.
- [Tổng kết thuật toán](../pdf/Tong_ket_thuat_toan_BMA4002.pdf): 46 mục chuyên đề trong 7 nhóm, nhấn mạnh cơ chế, ý nghĩa tham số, ứng dụng, lựa chọn thay thế và giới hạn. Một mục có thể gồm nhiều thuật toán liên quan; không gọi con số 46 là số thuật toán độc lập.
- [Đối chiếu nội dung nguồn](coverage_short_guides.csv): 35 chủ đề của ma trận bản đầy đủ, chỉ vị trí tương ứng ở từng bản ngắn. Các mục nâng cao chỉ tóm tắt nguyên lý được phân biệt với triển khai thực hành.

Cả hai dùng khổ A4, chữ thân bài 11pt, lề 1.7cm và font hỗ trợ tiếng Việt. Công thức và bảng được dàn lại để đọc trên giấy. Nội dung mới được biên soạn từ các nguồn đã đối chiếu trong bản đầy đủ, không phải dịch hoặc cắt trang nguyên văn giáo trình.

[Tải gói PDF, LaTeX và hướng dẫn (.zip)](https://raw.githubusercontent.com/EmYeuVatLy/Data-Mining-262-UEL/main/downloads/Bo_tom_tat_BMA4002.zip).

## Mã nguồn LaTeX

Hai thư mục sau có main.tex tự chứa và build.ps1; không cần ảnh hoặc module ngoài để biên dịch:

- [exam_reference/main.tex](exam_reference/main.tex)
- [algorithm_summary/main.tex](algorithm_summary/main.tex)

Mở PowerShell tại thư mục của từng bản và chạy:

```powershell
.\build.ps1
```

Hoặc chạy `xelatex -interaction=nonstopmode -halt-on-error main.tex` ba lượt. Cần XeLaTeX/MiKTeX hoặc TeX Live và các gói khai báo trong main.tex. Font dùng Times New Roman, Arial, Consolas; trên máy thiếu font có thể thay bằng bộ font có đủ tiếng Việt rồi kiểm tra lại bố cục. Không đóng gói font hệ điều hành.

Để tái tạo từ Markdown, cài các phụ thuộc phát triển của gói và chạy `python tools/build_short_guides.py` từ gốc Data_Mining_Study_Package. Các tệp exam_reference.md và algorithm_summary.md là bản thảo để chỉnh nội dung. Script check_short_guides.py kiểm tra log, vị trí chữ và render PDF, không thay bước xem ảnh bằng mắt.

## Kết quả kiểm tra

Xem [validation/checks.json](validation/checks.json) và [validation/REVIEW.md](validation/REVIEW.md). Hai bản được biên dịch ba lượt, kiểm tra thiếu ký tự, tràn lề, tham chiếu và render toàn bộ. Không có thuật toán thực nghiệm mới nên notebook gốc không bị sửa; các phép tính ví dụ giữ nhất quán với bộ ví dụ đã kiểm chứng. Hai bản này bổ sung, không thay thế giáo trình 109 trang và notebook 33 bài.

Nguồn và giấy phép theo [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md). Giữ bản đầy đủ khi cần chứng minh, lời giải dài, output thực nghiệm hoặc đọc code từng bước.
