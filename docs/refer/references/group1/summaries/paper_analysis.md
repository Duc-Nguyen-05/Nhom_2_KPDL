# Phân tích Chi tiết Các Bài báo Nghiên cứu (Nhóm 1)

Tài liệu này tổng hợp và phân cực các thông tin quan trọng từ 6 bài báo nghiên cứu về dự báo xâm nhập mặn và thủy văn tại khu vực Đồng bằng sông Cửu Long (ĐBSCL).

---

## 1. So sánh các mô hình MLR, RFR và ANN trong dự báo độ mặn sông Hàm Luông (2022)
**Tác giả:** Pham et al.

### **Bài toán**
Dự báo độ mặn hàng tuần tại trạm Mỹ Hóa trên sông Hàm Luông, tỉnh Bến Tre. Đây là khu vực chịu ảnh hưởng mặn nghiêm trọng, cần giải pháp dự báo sớm để bảo vệ nông nghiệp.

### **Tập dữ liệu**
- **Quy mô:** Dữ liệu hàng tuần từ năm 2012 đến 2020.
- **Đầu vào:** Độ mặn tuần trước tại trạm Mỹ Hóa, độ mặn tại các trạm lân cận (An Thuận, Sơn Đốc, Bình Đại, Mỹ Hóa), mực nước cao nhất và thấp nhất.

### **Phương pháp**
- **Thuật toán:** Multiple Linear Regression (MLR), Random Forest Regression (RFR) và Artificial Neural Network (ANN).
- **Quy trình:** Tiền xử lý dữ liệu, lựa chọn biến đặc trưng dựa trên tương quan, huấn luyện và đánh giá qua RMSE, MAE, R2.

### **Kết quả**
- **Mô hình tốt nhất:** **ANN** cho kết quả vượt trội so với MLR và RFR (R2 đạt khoảng 0.94).
- **Khám phá:** Độ mặn của các trạm lân cận và mực nước có tác động mang tính quyết định đến độ mặn tại trạm mục tiêu.

### **Engineer Insights**
- **Feature Engineering:** Đối với các dòng sông có mạng lưới trạm dày đặc, việc đưa độ mặn từ các trạm cửa sông hoặc trạm lân cận vào làm biến đầu vào (cùng với lag-time) giúp tăng độ chính xác đáng kể.
- **Model Choice:** ANN mạnh mẽ hơn trong việc nắm bắt các quan hệ phi tuyến phức tạp của dòng chảy và mặn so với các mô hình hồi quy truyền thống.

---

## 2. Dự báo độ mặn ngắn hạn tại Sóc Trăng sử dụng các thuật toán Học máy (2025)
**Tác giả:** Dang et al.

### **Bài toán**
Dự báo độ mặn ngắn hạn (lead time lên đến 16h) tại các trạm ven biển tỉnh Sóc Trăng.

### **Tập dữ liệu**
- **Quy mô:** Dữ liệu theo giờ (2h/bước) trong các mùa khô từ 2013-2020.
- **Đầu vào:** Độ mặn (Trần Đề, Long Phú, Đại Ngãi, Sóc Trăng, An Lạc Tây), mực nước (Trần Đề) và lưu lượng (Cần Thơ).

### **Phương pháp**
- **Thuật toán:** RFR, SVR, LSTM, ANN, XGBoost, Ridge Regression.
- **Đặc điểm:** Sử dụng **PACF (Partial Autocorrelation Function)** để xác định lead time tối ưu là 16h. Dùng Grid Search CV để tối ưu tham số.

### **Kết quả**
- **Mô hình tốt nhất:** **RFR** và **SVR** đạt hiệu suất cao nhất và ổn định nhất (R2 > 0.97).
- **Khám phá:** LSTM trong nghiên cứu này cho kết quả kém hơn do hạn chế về lượng dữ liệu huấn luyện hoặc cấu trúc chưa tối ưu cho dự báo cực ngắn hạn.

### **Engineer Insights**
- **Lead Time Optimization:** Sử dụng PACF là phương pháp chuẩn để xác định "cửa sổ nhìn lại" (look-back window) hoặc thời gian dự báo tối ưu.
- **Short-term Strategy:** Đối với dự báo dưới 24h, các thuật toán Ensemble (RFR, XGBoost) hoặc SVR thường cho kết quả ổn định và nhanh hơn các mô hình Deep Learning phức tạp.

---

## 3. Tối ưu hóa mô hình LSTM bằng phương pháp Bayesian tại trạm Đại Ngãi (2023)
**Tác giả:** Nguyen et al.

### **Bài toán**
Dự báo độ mặn đa bước (multistep-ahead) từ 1 đến 7 ngày tại trạm Đại Ngãi, Sóc Trăng.

### **Tập dữ liệu**
- **Quy mô:** Dữ liệu độ mặn cao nhất hàng ngày mùa khô 2020 và 2021.
- **Đặc điểm:** Dữ liệu chỉ gồm chuỗi thời gian độ mặn (univariate).

### **Phương pháp**
- **Thuật toán:** **LSTM** kết hợp **Bayesian Optimization**.
- **Quy trình:** Dùng Bayesian để tìm bộ siêu tham số (layers, units, dropout, learning rate) và lag-time tối ưu thay vì thử sai thủ công.

### **Kết quả**
- **Hiệu năng:** Dự báo 1 ngày đạt R2 ~ 0.90; dự báo 7 ngày vẫn đạt R2 ~ 0.51 - 0.72.
- **Khám phá:** Việc tối ưu hóa bằng Bayesian giúp LSTM vượt qua rào cản về độ phức tạp của việc cấu hình mô hình.

### **Engineer Insights**
- **Hyperparameter Tuning:** Bayesian Optimization hiệu quả hơn nhiều so với Grid Search khi làm việc với các mô hình Deep Learning có nhiều tham số.
- **Multistep Forecasting:** Sai số tích lũy (error accumulation) là vấn đề lớn khi dự báo xa, cần cân nhắc chiến lược recursive-predict hoặc direct-predict cho từng lead time.

---

## 4. Dự báo chuỗi thời gian lưu lượng nước tại Tân Châu (2024)
**Tác giả:** Lê Trung Can & Trần Phước Lộc

### **Bài toán**
Dự báo lưu lượng nước hàng tháng tại trạm Tân Châu (sông Tiền), một biến số đầu vào quan trọng cho các mô hình mặn.

### **Tập dữ liệu**
- **Quy mô:** Dữ liệu 30 năm (1992-2021).
- **Đặc điểm:** Dữ liệu có tính mùa vụ (seasonality) và xu hướng (trend) rõ rệt.

### **Phương pháp**
- **Thuật toán:** Holt-Winters, ARIMA, Linear Regression, RF, GBM, AutoML.
- **Kỹ thuật:** Tạo biến lag_12 và moving average để mô hình "hiểu" được tính chu kỳ 12 tháng của sông ngòi.

### **Kết quả**
- **Mô hình tốt nhất:** **GBM (Gradient Boosting Machine)** với kỹ thuật tìm kiếm lưới nâng cao cho kết quả tốt nhất (MAPE ~ 13%).

### **Engineer Insights**
- **Data Seasonality:** Với dữ liệu thủy văn, việc tạo thêm biến phái sinh như `month_index`, `lag_12` (chu kỳ năm) và `moving_average` là bắt buộc để mô hình đạt độ chính xác cao.
- **AutoML:** AutoML (như h2o) là công cụ tốt để nhanh chóng benchmark nhiều mô hình nhưng thường tốn tài nguyên.

---

## 5. Phân tích mô hình ML và DL dự báo mặn trên diện rộng ĐBSCL (2025)
**Tác giả:** Nguyen Duc Phong et al.

### **Bài toán**
Dự báo độ mặn theo giờ tại 4 trạm trọng điểm: Cầu Quan, Trà Vinh, Bến Trại, Trần Đề.

### **Tập dữ liệu**
- **Quy mô:** 5 năm (2015-2020), bao gồm cả các đợt hạn mặn lịch sử.
- **Đầu vào:** Lưu lượng thượng nguồn (Tân Châu, Châu Đốc) và mực nước triều (Vàm Kênh, Bến Trại, Trần Đề).

### **Phương pháp**
- **Thuật toán:** XGBoost, GB, SVR, LSTM, RNN, ANN.
- **Đặc điểm:** Sử dụng **PDP (Partial Dependence Plots)** để giải thích ảnh hưởng của từng biến đầu vào tới dự báo.

### **Kết quả**
- **Mô hình tốt nhất:** **LSTM** và **XGBoost**.
- **Khám phá:** Thượng lưu (Cầu Quan, Trà Vinh) phụ thuộc nhiều vào lưu lượng đẩy từ thượng nguồn. Hạ lưu (Trần Đề) phụ thuộc gần như hoàn toàn vào thủy triều.

### **Engineer Insights**
- **Spatial Heterogeneity:** Không nên dùng chung một bộ trọng số hoặc cấu trúc cho tất cả các trạm. Cần phân loại trạm theo mức độ ảnh hưởng của triều vs lưu lượng.
- **Explainability:** Sử dụng PDP giúp "mở hộp đen" AI, xác định được ngưỡng lưu lượng (threshold) mà tại đó mặn bắt đầu xâm nhập sâu.

---

## 6. Tổng kết Insights cho AI Research Engineer

| Khía cạnh | Khuyến nghị từ nghiên cứu |
| :--- | :--- |
| **Thuật toán** | **LSTM** cho chuỗi thời gian dài; **XGBoost/RFR** cho dự báo ngắn hạn & quan hệ phi tuyến. |
| **Xử lý dữ liệu** | Luôn dùng **PACF/ACF** để chọn lag-time. Chuẩn hóa **MinMaxScaler** là lựa chọn phổ biến nhất. |
| **Biến đầu vào** | Kết hợp: Độ mặn quá khứ + Mực nước triều + Lưu lượng thượng nguồn + Mặn trạm lân cận. |
| **Tối ưu hóa** | Ưu tiên **Bayesian Optimization** cho các mô hình Deep Learning. |
| **Độ khó** | Trạm cửa sông luôn khó dự báo hơn trạm nội đồng do nhiễu thủy triều. |
