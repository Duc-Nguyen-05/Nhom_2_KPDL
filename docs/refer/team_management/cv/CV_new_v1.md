**Hệ thống AI Dự báo Nguy cơ Xâm nhập mặn ĐBSCL** | *09/2025 – 05/2026*
*Trưởng nhóm (Giải Nhất NCKH cấp Khoa, Giải Ba cấp Trường)*
*Công nghệ: Python, XGBoost, Scikit-learn, Optuna, Pandas*
* **Thu thập dữ liệu:** Tự động hóa trích xuất dữ liệu qua **phân tích luồng mạng** đối với chuỗi mực nước (15 phút/lần) từ MRC và dữ liệu chất lượng nước từ MKDC (chắt lọc được **2.196 bản ghi cốt lõi** từ hơn 300 trạm trong 6 năm mùa khô, tháng 3-6), **tiết kiệm 150 USD** chi phí.
* **Tiền xử lý & Làm sạch:** Thiết kế cơ chế làm sạch tích hợp **tri thức vật lý** để xử lý tập dữ liệu thưa thớt; ứng dụng **hệ thức Knudsen** nội suy chéo Mặn/Clorua và thuật toán **Stochastic PMM-KNN** nhằm khôi phục dữ liệu mực nước đứt gãy mà vẫn bảo toàn dao động triều tự nhiên.
* **Khai phá & Tinh gọn:** Khai phá **31 đặc trưng** không gian - thời gian (bao gồm khoảng cách Haversine, trễ động lực học); ứng dụng độ lợi thông tin của thuật toán **XGBoost** để tinh gọn thành **24 biến giàu thông tin nhất**, **giảm thiểu đáng kể hiện tượng đa cộng tuyến**.
* **Thiết kế Hệ thống:** Xây dựng luồng học máy lai hai giai đoạn (**XGBoost Phân loại và Hồi quy**) chuyên biệt cho **dữ liệu bùng nổ điểm không**; truyền trực tiếp xác suất đầu ra của lớp phân loại làm đặc trưng mồi cho lớp hồi quy (**Probability Stacking**) kết hợp **phạt trọng số động**.
* **Kết quả & Triển khai:** Lớp phân loại đạt độ chính xác 93.41% (**độ chính xác cân bằng 93.57%, MCC 0.86** - giảm thiểu tối đa cảnh báo giả vùng nước ngọt), lớp hồi quy bám sát đỉnh mặn với **R² 0.76 và sai số MAE 2.07‰**; triển khai thành công **website tích hợp bản đồ tương tác** hiển thị trực tiếp tọa độ và độ mặn dự báo.

---

**AI-Driven Saltwater Intrusion Forecasting System** | *09/2025 – 05/2026*
*Project Leader (1st Prize Faculty, 3rd Prize University Scientific Research)*
*Tech Stack: Python, XGBoost, Scikit-learn, Optuna, Pandas*
* **Data Collection:** Automated data extraction via **network analysis** for continuous water level data (15-min intervals) from MRC and water quality data from MKDC (filtering **2,196 core records** from >300 stations during dry seasons, Mar-Jun, 2016-2022), **saving $150** in data acquisition costs.
* **Data Preprocessing:** Engineered a **physics-informed** cleaning mechanism to handle highly sparse datasets; applied the **Knudsen relation** for Salinity/Chloride cross-imputation and **Stochastic PMM-KNN** to recover missing water level data while preserving natural tidal variance.
* **Feature Engineering:** Extracted **31 spatiotemporal features** (including Haversine distance and hydrodynamic lags); utilized **XGBoost Information Gain** to select the **24 most informative variables**, **significantly reducing multicollinearity**.
* **System Design:** Designed a dual-stage hybrid machine learning pipeline (**XGBoost Classification & Regression**) tailored for **zero-inflated data**; propagated the classifier's output probability as an input feature for the regressor (**Probability Stacking**) coupled with **dynamic sample weights**.
* **Results & Deployment:** Achieved 93.41% classification accuracy (**93.57% Balanced Acc, 0.86 MCC** - drastically reducing false alarms in freshwater zones), while the regression layer tracked peak salinity with **0.76 R² and 2.07‰ MAE**; successfully deployed an **interactive web map** visualizing real-time coordinates and salinity forecasts.
