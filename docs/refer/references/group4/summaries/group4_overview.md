# Tổng quan Nhóm 4: Mô hình số, Hệ thống cảnh báo và Chiến lược quản lý

## 1. Giới thiệu chung
Nhóm nghiên cứu số 4 tập trung vào các công cụ và hệ thống thực tiễn nhằm chuyển hóa dữ liệu nghiên cứu thành các giải pháp hữu hình. Các nghiên cứu trong nhóm này cung cấp nền tảng về:
- Cấu trúc mô hình vật lý mật độ thay đổi (SEAWAT, MIKE 11).
- Tích hợp công nghệ phần mềm (Python, GIS, Mobile App) vào quan trắc xâm nhập mặn.
- Phương pháp tối ưu hóa chiến lược đẩy mặn (Simulation-Optimization).
- Hiểu rõ cơ chế cạnh tranh giữa lưu lượng sông và nước biển dâng.

## 2. Các phương pháp mô hình hóa chính
Dựa trên tổ hợp bài báo, có 3 hướng tiếp cận chính đang được áp dụng:

| Phương pháp | Công cụ tiêu biểu | Ưu điểm | Nhược điểm |
| :--- | :--- | :--- | :--- |
| **Mô hình toán (Numerical)** | SEAWAT, MIKE 11 | Độ chính xác vật lý cao, mô phỏng được nêm mặn 3D. | Đòi hỏi dữ liệu địa chất và biên thượng lưu rất chi tiết. |
| **Mô hình Hybrid (S-O)** | SEAWAT + ANNs | Tối ưu hóa được các kịch bản quản lý trong thời gian thực. | Cần dữ liệu huấn luyện (training data) lớn từ mô hình số. |
| **Học máy (Data-driven)** | CNN, Deep Learning | Xử lý dữ liệu chuỗi thời gian cực nhanh, hiệu quả với dữ liệu lịch sử. | Thiếu tính giải thích về cơ chế vật lý (Black box). |

## 3. Các phát hiện và Insight chiến lược
- **Lưu lượng sông là "Chìa khóa":** Nghiên cứu tại Mỹ (Cai et al., 2025) chứng minh rằng việc tăng nhẹ lưu lượng nước ngọt từ thượng lưu (10-35%) có thể trung hòa hoàn toàn tác động của 0.5m nước biển dâng. Điều này cho thấy quản lý vận hành hồ chứa là ưu tiên số 1 trong phòng chống mặn.
- **Tối ưu hóa vị trí Giếng tiêm (Injection Wells):** Thay vì đặt sát biển, việc đặt giếng tại vị trí "toe" (chóp nêm mặn) ở phía sâu trong đất liền mang lại hiệu suất đẩy mặn cao hơn với chi phí lưu lượng tiêm thấp hơn.
- **Kỹ thuật Surrogate Modeling:** Để vận hành hệ thống cảnh báo sớm tích hợp tối ưu hóa (như hệ thống tại Đài Loan), việc sử dụng ANNs để thay thế mô hình số phức tạp là cần thiết để đạt tốc độ phản hồi tính bằng giây thay vì bằng giờ.
- **Tích hợp đa nền tảng:** Hệ thống tại Nam Định (Việt Nam) cho thấy việc kết nối Mô hình số -> Python (xử lý dữ liệu) -> GIS (hiển thị) -> Mobile App là hướng đi tối ưu để đưa thông tin dự báo đến cộng đồng.

## 4. Đề xuất cho mô hình dự đoán dự án
1. **Pipeline tích hợp:** Nên xây dựng pipeline linh hoạt cho phép cập nhật biên thượng lưu (từ mô hình mưa - dòng chảy hoặc dữ liệu thực) và biên triều để chạy mô hình thủy lực định kỳ.
2. **Module tối ưu hóa:** Nếu mục tiêu của dự án bao gồm cả việc điều tiết lấy nước tại các cống, nên nghiên cứu sử dụng **Surrogate model (ANNs/LightGBM)** để tìm thời điểm mở cống tối ưu.
3. **Phân vùng rủi ro:** Bản đồ cảnh báo nên được phân tầng theo tần suất kiệt ($P=90\%, P=95\%$) để người nông dân có thể chủ động trong kế hoạch canh tác dài hạn.

## 5. Kết luận
Nhóm 4 phản ánh xu hướng kết hợp giữa **Vật lý (Physics)** và **Dữ liệu (Data)**. Thành công của một hệ thống dự báo không chỉ nằm ở độ chính xác của mô hình số mà còn ở khả năng tối ưu hóa chiến lược quản lý và tốc độ truyền đạt thông tin đến người dùng cuối qua các giao diện công nghệ hiện đại.
