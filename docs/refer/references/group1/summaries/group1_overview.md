# Tổng quan Nhóm Nghiên cứu 1: Dự báo Xâm nhập mặn & Thủy văn ĐBSCL

Tài liệu này tổng hợp cái nhìn toàn cảnh về các nghiên cứu trong Nhóm 1, tập trung vào việc ứng dụng học máy và học sâu để giải quyết bài toán mặn tại Đồng bằng sông Cửu Long (ĐBSCL).

---

## 1. Xu hướng Nghiên cứu
Qua phân tích 6 bài báo, có thể thấy sự chuyển dịch mạnh mẽ trong phương pháp luận:
- **Giai đoạn trước:** Sử dụng các mô hình thủy văn truyền thống (MIKE 11) hoặc thống kê đơn giản (ARIMA, Holt-Winters). Tuy có tính vật lý cao nhưng đòi hỏi dữ liệu đầu vào cực kỳ chi tiết (địa hình, mặt cắt sông) và chi phí tính toán lớn.
- **Giai đoạn hiện nay:** Chuyển sang mô hình **Data-driven (ML/DL)**. Xu hướng là kết hợp nhiều thuật toán (Ensemble Learning) và tối ưu hóa hiện đại (Bayesian Optimization) để tăng độ chính xác mà không cần giả định phức tạp về vật lý.

---

## 2. Phân tích So sánh các Phương pháp

Dựa trên kết quả thực nghiệm từ các nghiên cứu, dưới đây là bảng so sánh hiệu năng tương đối:

| Thuật toán | Loại | Ưu điểm | Nhược điểm | Phù hợp nhất cho |
| :--- | :--- | :--- | :--- | :--- |
| **LSTM** | Deep Learning | Nắm bắt tốt phụ thuộc thời gian dài, xu hướng mùa vụ. | Tốn tài nguyên, cần nhiều dữ liệu để đạt performance cao. | Dự báo trung hạn (1-7 ngày) & chuỗi thời gian dài. |
| **XGBoost / GBM** | Ensemble | Hiệu suất cực cao, nắm bắt tốt các tương tác phi tuyến (ví dụ: triều vs lưu lượng). | Dễ bị overfitting nếu không Tuning kỹ. | Dự báo điểm (point forecast) & các trạm cửa sông phức tạp. |
| **Random Forest (RFR)** | Ensemble | Ổn định, ít nhạy cảm với nhiễu, không cần chuẩn hóa dữ liệu phức tạp. | Có thể kém hơn XGBoost ở các tập dữ liệu cực lớn. | Dự báo ngắn hạn (< 24h) & trạm nội đồng. |
| **SVR** | Machine Learning | Hiệu quả với tập dữ liệu vừa và nhỏ, rất ổn định. | Khó tối ưu hóa khi số lượng feature quá lớn. | Dự báo ngắn hạn. |
| **ANN** | Deep Learning | Linh hoạt, nắm bắt quan hệ phi tuyến tốt. | Dễ rơi vào cực tiểu địa phương. | Khi không có cấu trúc chuỗi thời gian rõ rệt. |

---

## 3. Mô hình Dữ liệu Chung (Common Data Features)
Để xây dựng một hệ thống dự báo mặn thực tế, các biến số sau đây được xác nhận là quan trọng nhất:

1.  **Dữ liệu Độ mặn (Target & Lag):** Độ mặn quá khứ tại chính trạm đó (t-1, t-2... t-n).
2.  **Mực nước (Water Level):** Đại diện cho ảnh hưởng của thủy triều (biến số quan trọng nhất tại cửa sông).
3.  **Lưu lượng (Discharge):** Đại diện cho khả năng đẩy mặn từ thượng nguồn (biến số quan trọng nhất tại thượng lưu và nội đồng).
4.  **Dữ liệu trạm lân cận (Spatial correlation):** Độ mặn tại các trạm xa hơn về phía biển thường là "tín hiệu sớm" cho các trạm bên trong.

---

## 4. Lộ trình Xây dựng Mô hình Dự báo Thực tế (Engineering Roadmap)

### **Bước 1: Lựa chọn Lead Time & Window Size**
Sử dụng **PACF** để xác định bao nhiêu bước thời gian quá khứ là đủ. Nghiên cứu chỉ ra lead time 16h là tối ưu cho dự báo ngắn hạn tại Sóc Trăng.

### **Bước 2: Tiền xử lý & Feature Engineering**
- Loại bỏ nhiễu, xử lý outlier bằng phương pháp Z-score hoặc Moving Median.
- Chuẩn hóa: **MinMaxScaler** thường cho kết quả ổn định nhất cho các mô hình DL.
- Tạo đặc trưng phái sinh: `hour_of_day`, `is_dry_season`, `lag_features`.

### **Bước 3: Lựa chọn Strategy theo trạm**
- **Trạm cửa sông (Estuary):** Ưu tiên **XGBoost/GBM** kết hợp mực nước triều dày đặc.
- **Trạm nội đồng (Inland/Upstream):** Ưu tiên **LSTM** kết hợp lưu lượng thượng nguồn và tính mùa vụ.

### **Bước 4: Tối ưu hóa**
Không nên dùng Grid Search thủ công. Hãy triển khai **Bayesian Optimization** để tự động tìm `learning_rate`, `number_of_layers`, và `dropout_rate`.

---

## 5. Research Gaps & Hướng phát triển
- **Dữ liệu Khí tượng:** Ít bài báo đưa biến Mưa (Precipitation) và Gió (Wind) vào mô hình, dù chúng có ảnh hưởng đến dòng chảy mặt và sóng triều.
- **Mô hình Lai (Hybrid):** Sự kết hợp giữa mô hình vật lý (để lấy framework) và mô hình ML (để bù đắp sai số) - **Physics-Informed Neural Networks (PINNs)** là hướng đi tiềm năng nhất hiện nay.
- **Real-time Deployment:** Hầu hết nghiên cứu dừng lại ở mức mô phỏng trên tập test tĩnh. Việc triển khai hệ thống dự báo real-time với data pipeline tự động là bước cần thiết tiếp theo.
