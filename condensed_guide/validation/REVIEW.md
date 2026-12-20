# Kiểm tra bản ôn tập hợp nhất

Kết quả v2: 75 trang, 19 chương, 172 bookmark; 12 câu trắc nghiệm và 3 bài tự luận. Ma trận mới đối chiếu 276 trang/sáu tệp slide, 70 mục lý thuyết chính/13 chương giáo trình và 12 nhóm yêu cầu học phần. Ma trận 35 nhóm cũ được giữ làm tra cứu tổng quát.

- Biên dịch XeLaTeX ba lượt: không có overfull, thiếu ký tự, nhãn/citation chưa định nghĩa hoặc liên kết nội bộ không hợp lệ.
- Render đủ 75 trang; không phát hiện chữ vượt vùng an toàn, trang gần trống hoặc font thiếu dữ liệu nhúng.
- Đã xem toàn bộ ảnh tổng quan, xem riêng trang PCA, cây FP, so sánh cây/Bayes, EM/fuzzy, LOF, code và lời giải ở độ phân giải đầy đủ. Bảng ngắn được giữ nguyên khối; bảng đối chiếu dài lặp tiêu đề khi sang trang.
- 107 kiểm tra số học đạt: các ví dụ cũ và mới về moment, chi-bình phương, copula, Bayes trong slide, gain ratio, phân vị/Poisson/Tobit/Huber/FE, các chỉ số cụm, LOF và spectral minh họa.
- Ba đoạn mã in trong tài liệu đã chạy độc lập với đủ import. Pipeline chỉ fit quá trình xử lý trong train/CV; hai ví dụ còn lại đối chiếu support/lift và DBSCAN với phép tính tay.
- Nguồn LaTeX lấy từ ZIP đã biên dịch ba lượt trong một thư mục mới, không dùng các tệp biên dịch cũ; số trang và toàn bộ văn bản khớp PDF bàn giao. Bằng chứng ở `archived_source_rebuild.json`.
- Đã bổ sung phần ký hiệu chung và theo chương; chỉnh các cách diễn đạt dễ gây nhầm trong slide, nêu rõ giả định/mẫu số/quy ước và các bước tính. Chương 19 ghi các điểm cần đọc có điều kiện.

Tệp máy đọc: `checks.json`, `math_checks.json`, `code_execution.json`, `source_audit_summary.json`, `source_fingerprints_review.json`. Các CSV `slide_page_audit.csv`, `book_section_audit.csv`, `syllabus_audit.csv` ở thư mục cha nêu nguồn và chương nhận nội dung. Ảnh render được lưu tại máy trong `validation/pages/`. Đối chiếu xác nhận phạm vi chủ đề học phần; không đồng nghĩa sao chép trọn sách 740 trang, toàn bộ lời giải bài tập hoặc triển khai mọi thuật toán. Mức nguyên lý/tổng quan được ghi riêng trong ma trận.
