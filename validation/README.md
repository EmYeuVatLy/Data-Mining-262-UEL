# Hồ sơ kiểm tra

- [execution_report.md](execution_report.md): quy trình chạy và giới hạn.
- [execution_github.json](execution_github.json), [execution_zip.json](execution_zip.json): số cell, thời lượng, lỗi.
- [automated_checks.json](automated_checks.json): kiểm tra cuối PDF/notebook/code.
- [pdf_review.md](pdf_review.md): build, render và kiểm tra bằng mắt.
- [editorial_review.md](editorial_review.md): biên tập thuật ngữ và hình thức lời giải.
- [math_audit.json](math_audit.json): 18 phép tính minh họa được kiểm tra.
- [source_discrepancies.md](source_discrepancies.md): khác biệt và hiệu chỉnh giữa nguồn.
- [web_sources.md](web_sources.md): trang tài liệu chính thức đã đối chiếu.

Ảnh render toàn bộ nằm local ở rendered, contact sheets ở contact_sheets. Những ảnh này không phải nguồn của PDF và không cần để build lại; gói ZIP giữ contact sheets, repository chỉ cần báo cáo. Không xem việc chạy được trên Windows là đã thử trực tiếp runtime Colab.
