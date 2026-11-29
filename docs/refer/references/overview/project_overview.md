# Tổng quan Dự án: Phân tích & Dự báo Xâm nhập Mặn (Saltwater Intrusion)

Đây là tài liệu phân tích tổng quan của dự án, được đúc kết từ 4 nhóm nghiên cứu: 
- Nhóm 1: Các nghiên cứu dự báo xâm nhập mặn và thủy văn tại ĐBSCL.
- Nhóm 2: Ứng dụng chuyên sâu Deep Learning và Neural Networks.
- Nhóm 3: Các phương pháp Machine Learning kết hợp (Ensemble), thuật toán Bayes và tự hồi quy.
- Nhóm 4: Mô hình số (Numerical Modeling) và các hệ thống cảnh báo/quản lý thực tiễn.

---

## 1. Bản chất bài toán

Bài toán dự đoán xâm nhập mặn bản chất là một **bài toán hồi quy chuỗi thời gian nhiều biến (Multivariate Time-Series Regression)** kết hợp với **yếu tố không gian (Spatiotemporal modeling)**. Mục tiêu cốt lõi là dự báo nồng độ muối, mức độ xâm nhập sâu vào nội đồng, từ đó phục vụ việc quản lý điều tiết nước ngọt tại các công trình cống, đập (Tactical Management) và lên kế hoạch phát triển kinh tế xã hội trước nguy cơ biến đổi khí hậu (Strategic Management).

Về mặt động lực học, quá trình xâm nhập mặn là sự cọ xát giữa hai lực lượng chính:
- Lực đẩy mặn ra biển: Lưu lượng nguồn nước xả từ thượng nguồn.
- Lực đẩy mặn đi sâu vào nội đồng: Thủy triều, gió từ biển đông, kết hợp với các tác động của biến đổi khí hậu (ví dụ: nước biển dâng, lượng mưa yếu).

## 2. Các thách thức chính

- **Bản chất dữ liệu phức tạp (Non-stationarity & Non-linearity):** 
  - Động lực dòng chảy biến thiên rất mạnh và phi tuyến tính (phi tuyến giữa triều cường, lưu lượng xả và độ mặn). 
  - Tính trễ (Lag effect): Thay đổi về lưu lượng ở thượng nguồn hoặc đỉnh triều hôm nay có thể mất vài ngày mới tác động đến độ mặn tại trạm đo dưới hạ nguồn.
- **Biến động bất thường chưa từng có (Black-swan Events):** Mô hình machine learning / deep learning thường dựa vào pattern trong quá khứ. Tuy nhiên, dưới tác động của biến đổi khí hậu nghiêm trọng, những đợt đỉnh mặn "chưa từng có" (salinity peaks, El-Nino) thường nằm ngoài dải phân phối của training data, khiến mô hình thường xuyên đánh giá thấp đỉnh triều (Peak underestimation).
- **Thách thức về không gian đa chiều:** Dự báo độ mặn tại 1 điểm (point-based) dễ thực hiện nhưng không cho cái nhìn toàn cảnh. Mô hình hóa cả trường không gian (spatial mapping) hệ thống sông ngòi chằng chịt 2D/3D (như khu vực ĐBSCL) tốn rất nhiều tài nguyên tính toán ở mô hình vật lý.
- **Thiếu hụt dữ liệu (Missing data):** Cảm biến hỏng hóc hoặc chịu ảnh hưởng của bão lũ, nhiễu dữ liệu. Đặc biệt là những giếng quan trắc (monitoring wells) thiếu đồng bộ về thời gian ghi nhận.

## 3. Dataset & Dữ liệu

Dataset trong quá trình dự báo xâm nhập mặn thường có cấu trúc đa biến.

- **Các tính năng (Features) cốt lõi:**
  1. *Lưu lượng và dòng chảy (Runoff/Discharge):* Chiếm trọng số quan trọng nhất (thường ~40% ảnh hưởng). 
  2. *Thủy triều (Tidal Level / Tidal Range):* Trọng số tiếp theo (~25%), tác động mang tính chu kỳ (nhật triều/bán nhật triều, triều cường/nước kém).
  3. *Mực nước (Water level), Mưa (Rainfall) và Khí hậu/Gió.*
- **Độ phân giải (Resolution):** Dữ liệu được lấy lặp lại theo giờ (15min, 1h) hoặc trung bình ngày (Daily). Điều này làm bật lên các chu kỳ tuần hoàn tự nhiên.
- **Tính năng mở rộng hiện đại:** Các nghiên cứu gần đây bổ sung cả hoàn lưu khí quyển (ENSO, PDO, NPI) hoặc dữ liệu viễn thám / GIS.

## 4. Các hướng tiếp cận chính

Có 3 trường phái phương pháp chính, với ưu nhược điểm riêng:

### 4.1. Khối mô hình vật lý / Toán học (Numerical Models - Nhóm 4)
- **Đại diện:** Mike 11/21, SEAWAT, PFLOTRAN, MODFLOW.
- **Nguyên lý:** Giải hệ các phương trình vi phân đạo đạo hàm riêng (Ví dụ: phương trình Navier-Stokes, phương trình bảo toàn khối lượng) mô phỏng chính xác bản chất vật lý của dòng chất lỏng và sự khuếch tán chất tan.
- **Khi nào nên dùng:** Cần lập quy hoạch dài hạn, mapping không gian 3D phức tạp, có sẵn ngân sách/thời gian để thu thập dữ liệu cấu hình địa hình, và ưu tiên độ tin cậy "tuyệt đối" về mặt định luật vật lý thay vì tốc độ.
- **Nhược điểm:** Tốn hàng ngàn giờ CPU để chạy mô phỏng. Do đó không phù hợp để cảnh báo real-time. Học phí tính toán vô cùng cao.

### 4.2. Khối AI / Deep Learning Chuỗi Thời Gian (Time-series DL - Nhóm 1, Nhóm 2)
- **Đại diện:** LSTM, GRU, CNN-LSTM, Dual-stream model, FNO.
- **Nguyên lý:** Tiếp cận theo hướng "Data Analytics / Black-box". Dùng Neural Net lấy chuỗi thời gian lịch sử kết hợp tính trễ (Lag t-1 tới t-4) để map ánh xạ đầu vào thành kết quả đầu ra. 
- **Khi nào nên dùng:** Xây dựng hệ thống cảnh báo sớm tác chiến (Tactical) real-time ở các trạm cố định, cần tốc độ inference chỉ mất vài giây thay vì vài ngày.
- **Nhược điểm:** Phụ thuộc cứng vào lịch sử, dễ trượt dự báo các sự kiện cực đoan, và gặp khó khăn với "Error Propagation" (lỗi tích lũy cấp số nhân khi dự báo vòng / rolling prediction đến t+7). Ở các mô hình thuần LSTM không đại diện tốt được sự phân bố theo mô hình không gian khu vực.

### 4.3. Khối kết hợp (Ensemble, Bayesian & Uncertainty ML - Nhóm 3)
- **Đại diện:** MARS, BMA (Bayesian Model Averaging), Dempster-Shafer, Adaboost kết hợp với các mô hình phi tuyến tính thông thường.
- **Nguyên lý:** Kết hợp nhiều mô hình cơ sở (Weak learners) để cản bù sai số. BMA hay lý thuyết Dempster-Shafer cấp thêm khoảng tin cậy (Uncertainty Bounds) bên cạnh 1 kết quả số vô hồn.
- **Khi nào nên dùng:** Ở những vùng dữ liệu thiếu hụt hoặc hay biến động dị thường, cần ra quyết định đi kèm mức độ rủi ro (ví dụ: "Độ mặn ngày mai có 90% cơ hội nẳm trong dải 10-15g/l").

## 5. Evaluation

Đánh giá các mô hình chủ yếu xoay quanh các độ đo cơ bản của regression, nhưng cần đi kèm độ bao phủ rủi ro:

- **Metrics phổ biến:** 
  - **RMSE / MAE:** Độ lệch tuyệt đối của nồng độ muối, giúp người dùng hiểu chuẩn xác sai số.
  - **NSE (Nash-Sutcliffe Efficiency):** Tiêu chuẩn trong ngành thủy văn học (Càng gần 1.0 càng tốt).
  - **R² (Hệ số xác định):** Biểu diễn mức tương quan và tính phù hợp của quy luật hồi quy.
- **Metrics mở rộng:** Rolling Precision (cho dự báo vòng), và Prediction Interval Coverage Probability (PICP) để đánh giá Ensemble & Bayesian – đánh giá mức độ bao phủ các out-liẻr của khoảng tin cậy.

## 6. Hạn chế của toàn bộ lĩnh vực

- **Khoảnh khắc Thiên Nga Đen (The Black-swan Problem):** Tất cả các mô hình học máy (Data-driven) gãy vỡ trước tác động của Biến đổi Khí hậu kiểu chưa có tiền lệ. Nếu Data chưa từng chứng kiến mức hạn năm 2016-2020 ở ĐBSCL, nó sẽ hoàn toàn bỏ qua các giá trị Peak (dự báo rất thấp so với thực tế). Đòi hỏi quy trình Re-training liên tục mỗi năm.
- **Tính "Hộp đen" (Black-Box / Explainable AI):** Trừ các thuật toán feature selection như CART, Boruta. Nhưng với các mô hình hiện tại (LSTM, GRU), cơ quan quản lý gặp khó khi DL không đưa ra cơ sở vật lý bảo chứng cho dự báo của nó (thiếu tính minh bạch vật lý).
- **Đào sâu khác biệt của không gian (Spatial extrapolation GAP):** Rất ít các mô hình hiện tại (Trừ số ít như GeoFUSE dùng U-FNO / Surrogate ML) có thể xuất thành công các bản đồ contour 2D/3D biểu thị toàn bộ lưu vực xâm nhập từ biển. Đa số chỉ là "Dự báo nhiều trạm cụ thể độc lập" thay vì "Toàn vùng hình học liên kết hữu cơ". Gợi ý có thể nghiên cứu Graph Neural Networks (GNN) để tạo liên kết đỉnh-cạnh trên mạng lưới cửa sông.

---
*Tài liệu đúc kết tổng hợp từ các Research Papers lưu trữ theo Group tại Workspace.*