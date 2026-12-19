# Dữ liệu và provenance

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
