# Báo cáo thực thi notebook

- Bản cuối: 100 cell, 33/33 cell code đã chạy từ kernel Python mới, không exception trong notebook.
- Cơ chế dữ liệu GitHub: tải lại từ commit 3104f0c26666586356e4dbb5943be734c251c5c6 trong thư mục làm việc mới. Lần cuối mất 43.82 giây trên máy kiểm tra, không tính như cam kết thời gian Colab.
- Cơ chế ZIP: 33/33 cell code chạy trong thư mục mới; 26.98 giây. 8 tệp ZIP đối chiếu byte với snapshot local, không sửa dữ liệu gốc.
- Đã lưu 10 ảnh biểu đồ trực tiếp trong output notebook, bên cạnh các bảng HTML và output văn bản; PDF/PNG biểu đồ cũng có trong outputs.
- Môi trường: Python 3.13 trên Windows, các phiên bản cụ thể ở colab/environment-tested.txt. Kernel do nbclient khởi tạo; notebook được nbformat.validate và compile từng code cell.
- Code in trong PDF lấy từ đúng cell notebook; kiểm tra chuỗi nguồn .py khớp notebook. Bản in có ký hiệu [cont] khi ngắt dòng; dùng .ipynb/.py để sao chép code.
- Đối chiếu cơ chế tự cài: gradient với sai phân; PCA với SVD/sklearn; k-means/DBSCAN với thư viện theo objective/ARI; Apriori/FP-growth/Eclat theo tập và số đếm; Bernoulli Bayes theo posterior.
- Có kiểm tra split, trùng nội dung spam, thứ tự ngày nhà ở, bảo toàn số dòng/tổng sau join và điều kiện metric phân cụm. Tập test không dùng chọn model spam hoặc alpha Ridge.
- Windows phát cảnh báo Proactor event loop từ zmq của trình thực thi. Đây là cảnh báo của hạ tầng runner; không có cell lỗi. Không tắt warning của mô hình để che hội tụ.

## Giới hạn kiểm chứng

Chưa chạy trực tiếp trong runtime Google Colab, chưa mount Drive và chưa kiểm thử tương tác hộp upload trên giao diện Colab. Luồng ZIP được thử bằng đường dẫn ZIP local với cùng hàm đọc/giải nén. Link Colab trỏ tới notebook GitHub, không tự tạo một bản riêng trên Drive người dùng.

Chưa nghiệm thu chế độ extended như một lần chạy riêng. Kết quả chính là standard. Nguồn thu thập ban đầu của từng dataset chưa xác minh độc lập. Các thí nghiệm benchmark/toy, fairness và anomaly không xác nhận kết quả nghiệp vụ hoặc nhân quả. Xem scope trong giáo trình và coverage_matrix.csv.
