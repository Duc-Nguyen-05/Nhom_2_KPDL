# Slide 1
**XÂY DỰNG CÁC MÔ HÌNH TRÍ TUỆ NHÂN TẠO NHẰM DỰ BÁO, CẢNH BÁO NGUY CƠ XÂM NHẬP MẶN KHU VỰC ĐỒNG BẰNG SÔNG CỬU LONG**

*   **Trường đại học Thủy lợi**
*   **Sinh viên thực hiện:**
    1. Lê Đức Nguyên – 65 CNTT – CNTT
    2. Phạm Ngọc Minh – K69 CNTT Việt Pháp – Trường CNTT&TT – ĐH Bách Khoa Hà Nội
*   **Giảng viên hướng dẫn:** TS. Tạ Quang Chiểu
*   **Hà Nội, ngày 17 tháng 5 năm 2026**

# Slide 2
**Tổng quan**
1. Giới thiệu
2. Mục tiêu
3. Quy trình
4. Kết quả
5. Kết luận

# Slide 3
- Xâm nhập mặn tại ĐBSCL diễn biến dị thường, gây thiệt hại nghiêm trọng cho sản xuất nông nghiệp.
- **Mục tiêu:** Xây dựng hệ thống Trí tuệ nhân tạo có khả năng cảnh báo sớm nguy cơ và dự báo giá trị thực tế cho các điểm quan trắc rải rác.

# Slide 4
**Giới thiệu - Thông tin bài toán**
1. Không gian: Tọa độ địa lý
2. Thời gian: Thời điểm quan trắc
3. Đặc điểm tự nhiên: (mực nước, lưu lượng, lượng mưa)
4. Chất lượng nước: Độ mặn, nồng độ Clorua.

# Slide 5
**Khó khăn**
1. Các trạm lấy mẫu rải rác, không liên tục theo thời gian.
2. Trạm đo không có lịch sử dài hạn, không thể sử dụng chuỗi thời gian.
3. Dữ liệu cảm biến nhiễu, thiếu nhiều do gián đoạn đo đạc.

# Slide 6
**Quy trình thực hiện**
- **Thu thập dữ liệu:** Thu thập dữ liệu từ nhiều nguồn.
- **Tiền xử lý dữ liệu:** Làm sạch, điền khuyết và đồng bộ dữ liệu quan trắc.
- **Tích hợp tri thức vật lý:** Kết hợp các quy luật thủy văn để tăng độ tin cậy dự báo.
- **Xây dựng mô hình:** Xây dựng mô hình XGBoost kết hợp phân loại và hồi quy.
- **Đánh giá và kiểm chứng:** Kiểm định hiệu quả mô hình bằng các chỉ số thống kê.

# Slide 7
**Thu thập dữ liệu - Nguồn dữ liệu**
Dữ liệu được thu thập từ các nguồn dưới đây:
- **Dữ liệu mực nước:** Thu thập từ Ủy hội sông Mekong (https://monitoring.mrcmekong.org/).
- **Dữ liệu chất lượng nước, không gian:** Thu thập từ Trung tâm dữ liệu vùng ĐBSCL - MKDC (https://mkdc.com.vn/).
*(Logos: Mekong River Commission, MKDC Mekong Delta Center)*

# Slide 8
**Phương pháp thu thập - Ví dụ: Dữ liệu mực nước**
- Truy cập trang dữ liệu mực nước Tân Châu (https://portal.mrcmekong.org/time-series/chart?ts=c27f981e158745a292dbdb5217f41921)
- Bật F12 vào phần Network, chọn Fetch/XHR.
- Tìm ở response mục có Name là: c27f981e158745a292dbdb5217f41921.

# Slide 9
**Thu thập dữ liệu - Kết quả thu thập**
Kết quả thu thập gồm các thông tin:
- **Trạm đo mực nước (6 trạm đại diện):** Tân Châu, Châu Đốc, Cần Thơ, Mỹ Thuận, Vĩnh Long, Gành Hào.
- **Trạm đo độ mặn (hơn 100 trạm):** Phủ khắp các tỉnh ven biển ĐBSCL.
- **Thời gian:** Từ năm 2018 đến 2024.

# Slide 10
**Tiền xử lý dữ liệu - Làm sạch dữ liệu**
Dữ liệu được chuẩn hóa, làm sạch trước khi sang bước nội suy:
- Chuyển đổi các cột số sang kiểu float và cột Date sang kiểu datetime.
- Các giá trị không hợp lệ được xử lý (chuyển sang NaN hoặc loại bỏ).
*(Table showing Matram, Date, Salinity, CL columns)*

# Slide 11
**Tiền xử lý dữ liệu - Điền khuyết dữ liệu**
Các giá trị khuyết được khôi phục, ưu tiên tri thức thủy văn:
- **Nội suy chéo vật lý:** Sử dụng hệ thức Knudsen: S = 1.80665 x Cl để khôi phục độ mặn khi biết Cl.
- **Nội suy tuyến tính:** Sử dụng khi dữ liệu bị khuyết cả Salinity và CL, nội suy trong phạm vi 3 ngày.
- Các ô trống biên được xử lý bằng phương pháp điền tiến (Forward Fill) và điền lùi (Backward Fill).

# Slide 12
**Tiền xử lý dữ liệu - Điền khuyết dữ liệu**
Trường mực nước được điền khuyết bằng thuật toán **Stochastic PMM-KNN**.
*(Graph: Kiểm tra phân phối TanChau_WL giữa dữ liệu gốc và sau khi điền)*

# Slide 13
**Tích hợp tri thức vật lý - Kỹ thuật Feature Engineering**
Để mô hình "hiểu" được bản chất thủy văn, chúng tôi tạo các đặc trưng:
- **Biến độ trễ (Lags):** Giá trị mực nước tại Tân Châu của 1-7 ngày trước đó (phản ánh thời gian nước chảy từ thượng nguồn về).
- **Biến chu kỳ (Cyclical Features):** Chuyển đổi ngày trong năm sang dạng hình Sin/Cos để mô phỏng chu kỳ mặn hàng năm.

# Slide 14
**Tiền xử lý dữ liệu - Feature Engineering**
- **Đặc trưng trễ:** Tạo các cột mực nước trễ cho trạm Tân Châu.
- **Đặc trưng thời gian:** Chuyển đổi Month và DayOfYear thành các đặc trưng sin/cos.
- **Bản đồ:** Hệ thống các trạm đo độ mặn trên toàn vùng ĐBSCL.

# Slide 15
**Tiền xử lý dữ liệu - Feature Engineering**
- **Thống kê cửa sổ trượt của mực nước Tân Châu:** Tính giá trị trung bình, độ lệch chuẩn, và giá trị lớn nhất trong 7 ngày gần nhất.
- **Độ bất thường:** Trừ đi giá trị trung bình khí hậu học tương ứng từ mực nước hiện tại.
- **Khoảng cách đến biển và trạm Tân Châu:** Tính toán khoảng cách địa lý bằng hàm Haversine và hệ số uốn khúc sông.

# Slide 16
**Tiền xử lý dữ liệu - Phân tích đặc trưng**
Các biến được giữ lại (95% điểm Gain để tránh nhiễu):
- latitude, TanChau_lag1_Anomaly, longitude, TanChau_WL_lag7, Dist_to_Sea_Nearest, TanChau_WL_lag1, Dist_to_TanChau...
*(Graph: XGBoost Feature Importance based on Gain)*

# Slide 17
**Xây dựng mô hình - Kiến trúc Hybrid XGBoost**
Bài toán đối mặt với hiện tượng **"Zero-Inflated"** (quá nhiều điểm độ mặn bằng 0 ở vùng nước ngọt). Chúng tôi sử dụng pipeline 2 giai đoạn:
1. **Giai đoạn 1 (Classification):** Xác định xem tại điểm đó có bị nhiễm mặn hay không (mặn/ngọt).
2. **Giai đoạn 2 (Regression):** Nếu bị nhiễm mặn, dự báo giá trị độ mặn cụ thể là bao nhiêu.
*(Diagram: Input Data -> XGBoost Classifier -> If Salty -> XGBoost Regressor -> Output Value)*

# Slide 18
**Xây dựng mô hình - Lựa chọn mô hình**
**Mô hình Phân loại:**
1. XGBoost
2. CatBoost
3. Logistic Regression

# Slide 19
**Xây dựng mô hình - Tham số mô hình XGBoost + XGBoost**
- **XGBoost Classifier:** n_estimators: 503, max_depth: 5, learning_rate: 0.028, subsample: 0.999, colsample_bytree: 0.659, gamma: 1.7697, scale_pos_weight: 4.996.
- **XGBoost Regression:** n_estimators: 583, max_depth: 10, learning_rate: 0.029, subsample: 0.623, colsample_bytree: 0.728, gamma: 0.018, reg_lambda: 0.1598.

# Slide 20
**Xây dựng mô hình - Tham số mô hình CatBoost + XGBoost**
- **CatBoost Classifier:** iterations: 316, depth: 7, learning_rate: 0.0859, l2_leaf_reg: 1.945, scale_pos_weight: 2.843...
- **XGBoost Regression:** n_estimators: 265, max_depth: 12, learning_rate: 0.015, subsample: 0.657, colsample_bytree: 0.745...

# Slide 21
**Xây dựng mô hình - Tham số mô hình Logistic Regression + XGBoost**
- **Logistic Regression:** C: 50.616, solver: lbfgs, max_iter: 2000, class_weight: balanced.
- **XGBoost Regression:** n_estimators: 468, max_depth: 9, learning_rate: 0.082, subsample: 0.699, colsample_bytree: 0.742...

# Slide 22
**Kết quả - Đánh giá mô hình**
So sánh các kiến trúc:
- **XGBoost + XGBoost:** Accuracy: 0.9091, F1: 0.9076, R2: 0.8196, MAE: 0.7185, RMSE: 2.1364.
- **CatBoost + XGBoost:** Accuracy: 0.8977, F1: 0.898, R2: 0.7956, MAE: 0.6664, RMSE: 2.3355.
- **Log. Regression + XGBoost:** Accuracy: 0.7977, F1: 0.8012, R2: 0.6107, MAE: 0.6724, RMSE: 2.3346.

# Slide 23
**Kết quả - So sánh nồng độ mặn dự báo và thực tế trên tập kiểm thử**
*(Two graphs showing "So sánh Thực tế vs Dự báo độ mặn tập test")*

# Slide 24
**Kết quả - So sánh các mô hình**
- **XGBoost + XGBoost:** Hiệu năng tối ưu toàn diện, xử lý tốt đặc trưng phi tuyến, kiểm soát overfitting tốt.
- **CatBoost + XGBoost:** CatBoost mạnh trong xử lý biến phân loại nhưng khả năng đồng bộ hóa khi kết hợp có phần giảm sút.
- **Logistic Regression + XGBoost:** Chạy nhanh, dễ giải thích nhưng không nắm bắt được mối quan hệ phi tuyến, dẫn đến sai số lan truyền.

# Slide 25
**Kết luận**
- **Hiệu quả mô hình:** Kiến trúc phân loại – hồi quy giúp xử lý dữ liệu mất cân bằng và tăng khả năng phát hiện đỉnh mặn.
- **Kết quả thực nghiệm:** Dự báo ổn định, bám sát xu thế, tiềm năng ứng dụng thực tế cao.
- **Hướng phát triển:** Tích hợp dữ liệu thời gian thực và các yếu tố khí tượng – thủy văn khác.

# Slide 26
**Xin cảm ơn đã lắng nghe!**
**THANK YOU FOR LISTENING**
