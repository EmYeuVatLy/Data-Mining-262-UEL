# Hướng dẫn notebook Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/EmYeuVatLy/Data-Mining-262-UEL/blob/main/colab/Data_Mining_Master_Colab.ipynb)

## Chạy lần đầu

1. Mở link, chọn Connect với runtime Python CPU. Có thể cần đăng nhập Google.
2. Đọc cell đầu. Giữ `DATA_MODE='github'` mặc định; notebook tải snapshot public đúng commit.
3. Runtime → Run all, cho phép thực thi notebook do bạn mở. Không cần API Twitter/Yahoo hay GPU.
4. Xem bảng/hình và phần giải thích ngay sau mỗi bài. Kết quả CSV/PDF/PNG được ghi vào `outputs`.
5. Nếu muốn lưu bản riêng, chọn File → Save a copy in Drive. Bản GitHub không tự ghi thay đổi vào Drive của bạn.

## Dữ liệu ZIP hoặc Drive

Đổi dòng `DATA_MODE=os.environ.get('DM_DATA_MODE','github')` thành `DATA_MODE='zip'` để chọn [Data_Mining_Data.zip](../data/Data_Mining_Data.zip). Chọn đúng một ZIP khi hộp upload hiện ra. Giải nén kiểm tra không có đường dẫn vượt thư mục. Không dùng Data_mining.zip chứa PDF thay cho ZIP dữ liệu này.

Với Drive, dùng `DATA_MODE='drive'`, cho phép mount theo giao diện Google và chỉnh `DATA_ROOT` tới thư mục của bạn, ví dụ `/content/drive/MyDrive/Data-Mining-with-Python`. Giữ nguyên cấu trúc thư mục và tên file. Nhánh Drive cần bạn cấp quyền; chưa được thử mount trong lần kiểm tra local.

Local Windows: `DATA_MODE='local'`, trước khi chạy đặt `os.environ['DM_DATA_ROOT']=r'D:\UEL\Data mining\Data Mining 262 UEL\Data-Mining-with-Python'` theo vị trí thực của bạn. Đường dẫn này chỉ dành local; Colab không nhìn thấy ổ D:.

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
