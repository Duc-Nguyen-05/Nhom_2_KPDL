# Phân tích chi tiết các nghiên cứu Nhóm 3: Ensemble, Bayesian và Autoregressive Models

Nhóm nghiên cứu này tập trung vào các phương pháp tiên tiến nhằm nâng cao độ chính xác dự báo bằng cách kết hợp nhiều mô hình (Ensemble), xử lý độ không chắc chắn (Bayesian) và khai thác tính chất chuỗi thời gian đặc thù (Long Memory).

---

## 1. Modeling saltwater intrusion using an integrated Bayesian model averaging method in the Pearl River Delta
**Tác giả:** Lin et al. (2019)

*   **Bài toán:** Dự báo nồng độ Chloride hàng ngày tại khu vực cửa sông Chu Giang (Pearl River Delta).
*   **Dataset:** Dữ liệu mặn tại các trạm Majiao, Sanzhou, Lianshiwan (2005-2015). Các yếu tố đầu vào: Lưu lượng sông, Thủy triều, Gió, Độ mặn trễ.
*   **Phương pháp:** 
    *   **Bayesian Model Averaging (BMA):** Kết hợp các dự báo từ Random Forest (RF), Support Vector Machine (SVM) và Extremum Neural Network (ENN).
    *   **Feature Selection:** Sử dụng Maximal Information Coefficient (MIC) và Pearson correlation để chọn lọc các biến ảnh hưởng nhất.
*   **Kết quả:** Mô hình BMA đạt NSE tối đa 0.79, vượt trội hơn bất kỳ mô hình đơn lẻ nào.
*   **Điểm mạnh/Hạn chế:**
    *   *Điểm mạnh:* Giảm thiểu rủi ro khi chọn sai mô hình đơn lẻ; cung cấp khoảng tin cậy cho dự báo.
    *   *Hạn chế:* Phụ thuộc vào chất lượng của các mô hình thành phần (base learners).
*   **Engineer Insights:** 
    *   Trong các bài toán thủy văn phức tạp, không có mô hình "vạn năng". Việc kết hợp các mô hình có cơ chế học khác nhau (Tree-based, Kernel-based, Neural-based) qua BMA giúp "trung hòa" sai số hệ thống.

---

## 2. Integrated Bayesian Machine Learning Modeling of Seawater Intrusion (IBMLM)
**Tác giả:** Yin et al. (2024)

*   **Bài toán:** Dự báo xâm nhập mặn quy mô thực tế và định lượng độ không chắc chắn từ cấu trúc mô hình.
*   **Dataset:** Dữ liệu thực địa tại một aquifer ven biển, tập trung vào TDS (Total Dissolved Solids).
*   **Phương pháp:** 
    *   **IBMLM:** Sử dụng BMA kết hợp với thuật toán Expectation-Maximization (EM) để ước lượng trọng số mô hình và phương sai sai số một cách tự động.
    *   Xây dựng phân phối xác suất cho kết quả dự báo thay vì chỉ đưa ra một con số duy nhất.
*   **Kết quả:** IBMLM cải thiện độ chính xác và cung cấp đánh giá độ tin cậy của dự báo tốt hơn các phương pháp thông thường.
*   **Điểm mạnh/Hạn chế:**
    *   *Điểm mạnh:* Khả năng định lượng độ không chắc chắn (Uncertainty Quantification) rất chi tiết.
    *   *Hạn chế:* Đòi hỏi tài nguyên tính toán lớn hơn do quá trình lặp của thuật toán EM.
*   **Engineer Insights:** 
    *   Khi triển khai hệ thống cảnh báo sớm, việc cung cấp "khoảng tin cậy" (ví dụ: mặn sẽ từ 2.0 - 2.5‰ với xác suất 95%) quan trọng hơn một con số chính xác nhưng dễ sai lệch.

---

## 3. WA-Heterogeneous Ensemble based on Dempster-Shafer theory of evidence
**Tác giả:** Roy & Datta (2020)

*   **Bài toán:** Dự báo xâm nhập mặn tại các tầng chứa nước ven biển sử dụng ensemble không đồng nhất.
*   **Dataset:** Dữ liệu mô phỏng và thực tế từ các aquifer ven biển.
*   **Phương pháp:** 
    *   **Heterogeneous Ensemble:** Kết hợp ANFIS, GPR, MARS, SVR, và Linear Regression.
    *   **Dempster-Shafer (D-S) Theory:** Sử dụng lý thuyết bằng chứng để cân đối trọng số các mô hình dựa trên nhiều chỉ số hiệu năng (MAE, RMSE, R2) đồng thời.
*   **Kết quả:** Ensemble dựa trên D-S cho kết quả ổn định và chính xác cao hơn cả phương pháp trung bình cộng đơn giản.
*   **Điểm mạnh/Hạn chế:**
    *   *Điểm mạnh:* Tận dụng tối đa ưu điểm của từng loại thuật toán khác nhau; rất mạnh trong việc xử lý dữ liệu nhiễu.
    *   *Hạn chế:* Cấu trúc toán học của D-S khá phức tạp để cài đặt thủ công.
*   **Engineer Insights:** 
    *   Thay vì chỉ dùng trung bình cộng trọng số, việc gán "niềm tin" cho mô hình dựa trên performance lịch sử (qua D-S theory) là một chiến lược ensemble cực kỳ thông minh khi các mô hình thành phần có hiệu năng chênh lệch lớn ở các vùng dữ liệu khác nhau.

---

## 4. Long memory-double autoregressive (LMDAR) model for long-term daily prediction
**Tác giả:** Lin et al. (2025)

*   **Bài toán:** Dự báo dài hạn (daily) số giờ vượt ngưỡng chloride tại 4 trạm ở Pearl River Estuary.
*   **Dataset:** Chuỗi thời gian hàng ngày từ 2005-2023 (~6,940 mẫu/trạm).
*   **Phương pháp:** 
    *   **Fractional Differencing (Sai phân phân số):** Giữ lại đặc tính "nhớ lâu" (long memory) của chuỗi thủy văn.
    *   **Double Autoregressive (DAR):** Mô hình hóa cả trung bình và biến động (variance) của chuỗi mặn.
*   **Kết quả:** Vượt trội hơn hẳn LSTM và GRU trong dự báo dài hạn (lead time 7-30 ngày). NSE đạt 0.51 - 0.82 cho dự báo 30 ngày.
*   **Điểm mạnh/Hạn chế:**
    *   *Điểm mạnh:* Ổn định trong dự báo dài hạn; mô hình thống kê nhẹ, không cần GPU.
    *   *Hạn chế:* Hiện tại chỉ dựa trên auto-regressive (giá trị quá khứ), chưa tích hợp tốt các biến ngoại biên.
*   **Engineer Insights:** 
    *   **Fractional Differencing** là một kỹ thuật preprocessing "vàng" cho dữ liệu mặn. Nó giúp chuỗi dừng (stationary) nhưng không làm mất đi thông tin xu hướng lâu dài như sai phân bậc 1 truyền thống.

---

## 5. Machine learning-based prediction and classification of SWI in Fujairah, UAE
**Tác giả:** Kassem et al. (2024/2025)

*   **Bài toán:** Đồng thời thực hiện Dự báo (Regression) giá trị TDS và Phân loại (Classification) chất lượng nước.
*   **Dataset:** 16 giếng ven biển, 14,212 quan trắc. Các biến: Hydraulic head, Distance to sea, Precipitation, Aquifer properties (K, Sy).
*   **Phương pháp:** So sánh 15 thuật toán ML. Tập trung mạnh vào các mô hình Boosting (LightGBM, CatBoost, XGBoost).
*   **Kết quả:** R2 ~ 0.95. LightGBM và CatBoost đứng đầu về hiệu năng dự báo.
*   **Điểm mạnh/Hạn chế:**
    *   *Điểm mạnh:* So sánh diện rộng các mô hình; trích xuất được công thức thực nghiệm (empirical formulas) từ feature importance.
    *   *Hạn chế:* Khu vực nghiên cứu là vùng cực khô hạn (hyper-arid), cơ chế có thể khác với vùng nhiệt đới như ĐBSCL.
*   **Engineer Insights:** 
    *   **Hydraulic Head** và **Distance from the coastline** luôn là hai biến quan trọng nhất. Nếu thiếu dữ liệu, ưu tiên thu thập hai biến này trước.
    *   CatBoost xử lý rất tốt các đặc trưng phân loại và dữ liệu có độ lệch lớn.

---

## 6. Tổng kết và Bài học kinh nghiệm cho Engineer

1.  **Chiến lược Ensemble:** Đối với xâm nhập mặn, ensemble các mô hình khác loại (Heterogeneous) luôn tốt hơn mô hình đơn lẻ. Nên sử dụng các phương pháp gán trọng số thông minh như BMA hoặc D-S theory.
2.  **Dự báo dài hạn (> 7 ngày):** Các mô hình Deep Learning (LSTM, GRU) thường gặp lỗi tích lũy khi dự báo rolling. Kỹ thuật **Fractional Differencing** và mô hình **LMDAR** cho thấy sự ổn định đáng kinh ngạc trong các lead-time dài.
3.  **Xử lý tính không dừng:** Luôn kiểm tra tính dừng (ADF/KPSS test) và tính nhớ (Hurst index). Nếu Hurst > 0.5, hãy cân nhắc sử dụng sai phân phân số thay vì sai phân bậc 1.
4.  **Quan tâm đến độ không chắc chắn:** Thay vì chỉ output một giá trị, hãy cố gắng xây dựng mô hình có output là phân phối xác suất (Bayesian ML) để hỗ trợ ra quyết định an toàn hơn.
