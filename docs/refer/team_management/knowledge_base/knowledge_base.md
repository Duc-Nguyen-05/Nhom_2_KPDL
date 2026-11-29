# PROJECT KNOWLEDGE BASE: AI for Saltwater Intrusion Prediction

## 1. Project Overview
- **Tên đề tài/dự án:** Xây dựng hệ thống trí tuệ nhân tạo dự báo, cảnh báo nguy cơ xâm nhập mặn khu vực ĐBSCL.
- **Vai trò:** Trưởng nhóm (Leader) của nhóm 2 người (hướng dẫn và phân công cho thành viên còn lại).
- **Thành tích:** Giải Nhất NCKH cấp Khoa, Giải Ba NCKH cấp Trường.
- **Bối cảnh và vấn đề:** Xâm nhập mặn đe dọa sinh kế và nông nghiệp ĐBSCL. Dữ liệu quan trắc rất thưa thớt, đứt gãy, và có tính chất zero-inflated (phần lớn là nước ngọt 0‰, đỉnh mặn thì hiếm và cực đoan).
- **Mục tiêu:** Xây dựng hệ thống cảnh báo sớm (phân loại rủi ro) và dự báo định lượng (hồi quy nồng độ mặn) có độ chính xác cao.

## 2. Dữ liệu (Data)
- **Nguồn cung cấp:**
  - **MRC (Mekong River Commission):** Cung cấp dữ liệu mực nước tại trạm Tân Châu với tần suất 15 phút/lần.
  - **MKDC (Mekong Delta Center):** Cung cấp dữ liệu chất lượng nước (độ mặn) ở hơn 300 trạm đo mặn ven biển.
- **Dataset size:** Dù có hơn 300 trạm nhưng bộ dữ liệu thu về cực kỳ thưa thớt, chỉ lọc được 2.196 bản ghi hữu ích.
- **Thời gian:** Mùa khô (Tháng 3 - Tháng 6), giai đoạn 2016-2022 (trừ 2018).

## 3. Engineering Pipeline
- Tự động hóa hoàn toàn bằng script Python. Sử dụng Network Analysis (Chrome DevTools) để bắt gói tin API ẩn (Fetch/XHR JSON) nhằm vượt qua rào cản tính phí (tiết kiệm 150 USD). Có Validation Layer cảnh báo thay đổi cấu trúc API.

## 4. Xử lý dữ liệu (Data Preprocessing)
- Chuẩn hóa định dạng, ép kiểu số thực, xử lý ký tự lạ.
- Lọc rác logic vật lý (Sanity Check): Loại bỏ mâu thuẫn giữa độ mặn và Clorua.
- **Cross-Imputation:** Dùng Hệ thức Knudsen ($S = 1.80665 \times Cl^-$) nội suy tương hỗ.
- **Stochastic PMM-KNN:** Khôi phục đứt gãy mực nước Tân Châu nhằm bảo toàn phương sai dao động triều tự nhiên thay vì làm phẳng bằng trung bình.

## 5. Feature Engineering & Selection
- **Khai phá Đặc trưng (31 features):**
  - Không gian: Khoảng cách Haversine nhân hệ số uốn khúc sông (1.3).
  - Thời gian: Mã hóa chu kỳ lượng giác (Sin/Cos).
  - Động lực học: Trễ 1-7 ngày (Lags) và Thống kê trượt 7 ngày (Rolling stats).
  - Dị thường (Anomaly) và Tương tác (Khoảng cách / Áp lực dị thường).
- **Feature Selection:** Ứng dụng thuật toán Information Gain của XGBoost để đánh giá, tinh gọn xuống 24 features tối ưu nhất nhằm loại bỏ hiện tượng đa cộng tuyến.

## 6. AI/ML Modeling (Kiến trúc hệ thống)
- **Tiếp cận:** Thiết kế hệ thống (Pipeline) dự báo lai hai giai đoạn (Dual-Stage Hybrid Architecture) kết nối tuần tự:
  - **Stage 1 (Classification - Gác cổng):** Mô hình XGBoost phân loại nhị phân ($P(S \ge 0.5‰)$). Sử dụng tỷ lệ trọng số bù trừ động xử lý mất cân bằng lớp.
  - **Stage 2 (Regression - Định lượng):** Mô hình XGBoost hồi quy biên độ mặn.
- **Probability Stacking:** Đầu ra của mô hình phân loại (Xác suất rủi ro $P_{salty}$) được truyền trực tiếp làm *đầu vào (feature)* cho mô hình hồi quy.
- **Xử lý Zero-inflated:** Hồi quy chỉ được huấn luyện trên mẫu $S > 0.2‰$, cắt bỏ dữ liệu nước ngọt. Dùng giá trị mặn thực tế làm Sample Weights để bắt đỉnh. Áp dụng Rào chắn logic: Nếu phân loại báo an toàn -> Ép kết quả hồi quy về 0.

## 7. Kết quả & Triển khai (Evaluation & Impact)
- **Metrics (XGBoost + XGBoost):** Accuracy 93.41%, Balanced Accuracy 93.57%, MCC 0.8675. $R^2$ 0.7683, MAE 2.0748 ‰.
- **Impact:** Gần như không xuất hiện cảnh báo giả ở vùng nước ngọt. Bám sát đỉnh mặn thực tế (35-38‰) mà không bị trễ pha thời gian.
- **Sản phẩm (Deployment):** Xây dựng website demo tích hợp bản đồ tương tác hiển thị tọa độ các địa điểm và độ mặn dự báo tương ứng.

## 8. Tech Stack
- Python, Numpy, Pandas, Scikit-learn, XGBoost, Optuna.
