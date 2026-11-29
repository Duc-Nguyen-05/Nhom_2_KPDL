# KNOWLEDGE BASE: MEKONG DELTA SALINITY INTRUSION FORECASTING SYSTEM

## MODULE 1: CƠ SỞ VẬT LÝ THỦY VĂN & ĐỘNG LỰC HỌC SÔNG NGÒI (Hydrological Physics)

**1.1. Thuyết Lan Truyền Thủy Triều (Tidal Propagation Theory)**
* **Định nghĩa:** Triều biển Đông (bán nhật triều không đều) và biển Tây (nhật triều) là "lực đẩy" (Push force) mang nước mặn vào đất liền. Biên độ triều càng lớn (kỳ triều cường - Spring tide), mặn càng lấn sâu.
* **Suy luận cho AI:** Khi giải thích mặn tăng đột biến, AI cần kiểm tra chu kỳ thời gian xem có trùng với kỳ triều cường (rằm hoặc mùng 1 m lịch) hay không.


**1.2. Nguyên lý Độ Trễ Thời Gian (Time-Lag Principle)**
* **Định nghĩa:** Dòng chảy thượng nguồn là "lực cản" (Pull force) đẩy mặn ra biển. Nước từ Tân Châu (sông Tiền) và Châu Đốc (sông Hậu) cần thời gian để chảy xuống các trạm hạ lưu.
* **Logic giải thích:** Trễ 1-3 ngày ảnh hưởng đến các trạm giữa lưu vực (Cần Thơ, Vĩnh Long). Trễ 5-7 ngày ảnh hưởng đến các trạm ven biển (Sóc Trăng, Trà Vinh, Bến Tre).
* **Quy tắc AI:** Nếu AI thấy Feature `Lag_7_Tân_Châu_Discharge` giảm mạnh, nó phải giải thích: *"Mực nước thượng nguồn suy giảm từ tuần trước đã bắt đầu ảnh hưởng đến hạ lưu, làm giảm sức đẩy ngọt, tạo điều kiện cho mặn xâm nhập."*

**1.3. Khoảng cách thực tế dòng chảy (Sinuosity & Haversine)**
* **Toán học:** Sông Mê Kông uốn khúc, nên việc tính toán sự pha loãng mặn không thể dùng đường chim bay (Haversine Distance). Khoảng cách thực tế dòng chảy ($D_{river}$) được xác định qua chỉ số Sinuosity Index ($S$):
    $$D_{river} = S \times D_{haversine}$$
* **Ứng dụng:** Giúp mô hình ML hiểu được tại sao hai trạm có vẻ gần nhau trên bản đồ nhưng mặn lại lan truyền mất nhiều thời gian hơn dự kiến.

---

## MODULE 2: NỀN TẢNG HÓA HỌC THỦY VỰC (Hydrochemical Foundations)

**2.1. Mối quan hệ Knudsen (Knudsen Relation)**
* **Toán học:** Nước biển có tỷ lệ ion tương đối ổn định. Độ mặn (Salinity - $S \text{ ‰}$) tỷ lệ thuận tuyến tính với nồng độ ion Clorua (Chlorinity - $Cl \text{ ‰}$) theo phương trình:
    $$Salinity = 1.80655 \times Chlorinity$$
* **Ứng dụng trong Pipeline (Physical Scrubbing):** AI sử dụng phương trình này làm "bộ lọc dối trá". Nếu cảm biến báo Độ mặn = $10 \text{ ‰}$ nhưng Clorua = $0$, AI tự động nhận diện đây là lỗi cảm biến (Sensor Drift/Failure) và chuyển thành giá trị `NaN` để tiền xử lý.

**2.2. Sự pha trộn bảo toàn (Conservative Mixing)**
* **Định nghĩa:** Sự thay đổi nồng độ mặn ở cửa sông hoàn toàn phụ thuộc vào tỷ lệ hòa trộn vật lý giữa khối nước biển ($S \approx 35 \text{ ‰}$) và nước ngọt sông ($S \approx 0 \text{ ‰}$), ít bị ảnh hưởng bởi các phản ứng hóa sinh sinh học khác.

---

## MODULE 3: KỸ THUẬT XỬ LÝ DỮ LIỆU & ĐẶC TRƯNG KHÔNG GIAN - THỜI GIAN

**3.1. Mã hóa chu kỳ thời gian (Cyclic Encoding)**
* **Toán học:** Tránh việc mô hình ML coi ngày 31/12 và ngày 01/01 là hai thái cực xa nhau. Chuyển đổi Ngày trong năm ($t$, từ 1 đến 365) thành tọa độ trên đường tròn đơn vị:
    $$Day_{sin} = \sin\left(\frac{2\pi \cdot t}{365}\right)$$
    $$Day_{cos} = \cos\left(\frac{2\pi \cdot t}{365}\right)$$
* **Cơ sở AI:** Giúp mô hình bắt được tính mùa vụ (Seasonality) của gió chướng và chu kỳ mùa khô/mưa một cách trơn tru.

**3.2. Nội suy dữ liệu thiếu (Predictive Mean Matching - PMM)**
* **Logic:** Không điền giá trị `NaN` bằng trung bình (Mean Imputation) vì sẽ làm mất các "đỉnh" mặn cực đoan. PMM tìm các quan trắc có đặc điểm tương đồng trong lịch sử và lấy giá trị thực tế của chúng để điền vào.
* **Lợi ích AI:** Giữ nguyên được phương sai (variance) và hình dạng phân phối xác suất gốc của dữ liệu, cực kỳ quan trọng để dự báo hạn hán lịch sử.

**3.3. Trích xuất Biến động bất thường (Climatology & Anomaly Modeling)**
* **Định nghĩa:** AI không chỉ học giá trị tuyệt đối mà học sự sai khác:
    $$Anomaly = Value_{current} - Mean_{historical}$$
* **Logic giải thích:** Nếu $Anomaly > 0$, AI giải thích rằng "Mặn năm nay đến sớm hơn hoặc gắt hơn so với trung bình nhiều năm", giúp lọc bỏ yếu tố nhiễu lặp lại hàng năm.

---

## MODULE 4: KIẾN TRÚC MÔ HÌNH MÁY HỌC (Hybrid Two-Stage XGBoost)

**4.1. Đặc thù dữ liệu: Zero-Inflated (Bùng nổ điểm Không)**
* **Bối cảnh:** Các trạm sông Mê Kông phần lớn thời gian trong năm có độ mặn bằng $0$ (nước ngọt). Mô hình Regressor truyền thống sẽ bị nhiễu và luôn có xu hướng dự báo ra các số nhỏ li ti (ví dụ: $0.05 \text{ ‰}$) thay vì $0$ tuyệt đối.


**4.2. Kiến trúc 2 Giai đoạn (Two-Stage Architecture)**
AI phải tuân thủ công thức chuỗi Markov phân lớp này để ra quyết định cuối cùng:
1.  **Stage 1: Binary Classifier (Detection Layer)**
    * Hỏi: *"Hôm nay có mặn hay không?"*
    * Output: Xác suất $P(S > 0)$.
2.  **Stage 2: Regression (Intensity Layer)**
    * Điều kiện: Chỉ chạy trên tập dữ liệu được huấn luyện có mặn.
    * Hỏi: *"Nếu có mặn, thì nồng độ là bao nhiêu?"*
    * Output: Cường độ dự kiến $E[S | S > 0]$.
3.  **Tích hợp cuối (Final Output Prediction):**
    $$Prediction = P(S > 0) \times E[S | S > 0]$$

**4.3. Cá nhân hóa theo vùng địa lý (Geospatial Segmentation)**
* **Region 1 (Bán đảo Cà Mau):** Chịu ảnh hưởng kép từ Biển Đông và Biển Tây, chế độ thủy triều phức tạp, hệ thống kênh rạch chằng chịt, dòng chảy thượng nguồn yếu. AI cần đánh trọng số cao cho đặc trưng thủy triều tại vùng này.
* **Region 2 (Hệ thống sông Cửu Long - Tiền/Hậu):** Dòng chính, chịu ảnh hưởng trực tiếp từ lưu lượng xả đập thủy điện và mực nước Tân Châu/Châu Đốc. AI cần đánh trọng số cao cho các features `Multilevel Lags`.

---

## MODULE 5: HỆ THỐNG CÁC CHỈ SỐ ĐÁNH GIÁ VÀ KIỂM CHỨNG (Evaluation Metrics)

Nhằm định lượng chuẩn xác hiệu năng của hệ thống Hybrid XGBoost, tránh những hiểu lầm do bản chất phân bố bất đối xứng của nồng độ muối thực địa, nghiên cứu quy chuẩn hóa quá trình kiểm định thông qua hệ thống gồm 4 trụ cột đánh giá chuyên sâu.

**5.1. Chỉ số đánh giá Mô hình Hồi quy (Regression Performance Metrics)**
Nhóm chỉ số này đo lường mức độ tinh xảo của mô hình trong việc dự báo ra cường độ mặn thực tế sau khi đã nhận diện thành công sự kiện xâm nhập.
*   **Hệ số xác định ($R^2$ - R-squared):** Đo lường tỷ lệ biến thiên của giá trị nồng độ mặn được mô hình giải thích triệt để bởi cấu trúc dữ liệu đầu vào. Với kết quả huấn luyện mô hình đạt mốc $0.73 - 0.76$, điều này chứng minh hệ thống AI đã định lượng và kiểm soát được lên đến 76% lực đẩy từ thủy triều và lực cản từ lưu lượng thượng nguồn. Các biến động không giải thích được phần lớn nằm ở các nhiễu địa phương (như người dân xả cống cục bộ).
*   **Sai số tuyệt đối trung bình (MAE - Mean Absolute Error):** Tính toán khoảng cách tuyệt đối trung bình giữa giá trị AI dự báo và con số thực đo của trạm quy đổi theo hàm lượng phần nghìn (‰). Trong quản trị tài nguyên nước, chỉ số này quyết định "ranh giới sinh tử" của sinh kế. Một mô hình có độ lệch lớn hơn vài phần nghìn có thể gây ra quyết định xả trạm lấy nước mặn đe dọa trực tiếp đến tính mạng hàng mẫu hoa màu.

**5.2. Chỉ số độ ổn định Cảnh báo sớm phân loại (Classification Stability Metrics)**
Hệ thống phòng tuyến số một. Đo lường xem mạng lưới phòng vệ có bắt trúng tần số xuất hiện của một đợt nước lợ (thường lập ngưỡng $\ge 0.2‰$) chuẩn xác hay không.
*   **Ma trận nhầm lẫn (Confusion Matrix):** Hệ thống lập mô hình lưới nhị phân kiểm đếm sự lẫn lộn giữa trạng thái nước ngọt (Fresh) và mặn (Salty). Sự tinh sạch của mô hình phụ thuộc vào việc triệt tiêu tỷ lệ Bỏ lọt rủi ro (Dự báo ngọt đi lấy nước nhưng lấy phải nước mặn - False Negative) và Giảm tải sai lầm phòng vệ thái quá (Ngập mặn chưa tới nhưng AI cảnh báo khống - False Positive).
*   **Diện tích dưới đường cong (ROC-AUC Curve):** Đo lường tổng thể năng lực phân chia ranh giới và xác suất sinh tồn của trí tuệ nhân tạo độc lập với ngưỡng quyết định. AUC càng đạt điểm tuyệt đối 1.0, bộ nhận diện càng miễn nhiễm trước những tín hiệu "giả mặn" từ tự nhiên.

**5.3. Chỉ số chuyên sâu độ bền vững dữ liệu Mất cân bằng (Advanced Robustness Metrics)**
Hệ thống mạng lưới sông rạch sinh thái nội đồng có bản chất thiên tính luôn chứa nước ngọt. Tức là tần số xuất hiện của một giá trị mặn khác $0$ là đặc biệt hiếm. Vì vậy, các chỉ số thường quy như Độ chính xác chung (Accuracy) bị đình chỉ tác dụng do có thể đoán lụi số 0 suốt vòng đời mô hình mà vẫn đúng 80%.
*   **Độ chính xác cân bằng (Balanced Accuracy Score):** San sẻ trọng số công bằng của sự nhầm lẫn trên cả hai tập thiểu số (Mặn) và đa số (Ngọt) để xem thực tế năng lực tìm kiếm thiểu số của hệ thống có hiệu năng ra sao.
*   **Chỉ số Cohen’s Kappa (Cohen’s Kappa Score):** Định lượng thống kê cực kỳ nghiêm khắc độ đồng thuận, ép triệt tiêu và bóc tách thẳng thừng mọi dự báo "trúng do may mắn ngẫu nhiên" để trả về bản chất kết quả lõi.
*   **Hệ số tương quan Matthews (Matthews Correlation Coefficient - MCC):** Tuyến phòng ngự đánh giá cuối cùng mang tính quyết định trong bài toán phân loại mất cân bằng độ lợi. Cấu trúc học lý thuyết MCC yêu cầu lưới nhị phân trả kết quả dự báo xuất sắc đều nhau ở cả tập ngọt dương tính thực và mặn âm tính lọt lưới mới được sinh điểm số (lý tưởng đạt +1).

**5.4. Phân tích phần dư và Giới hạn sai số bất khả kháng (Residual and Error Analysis)**
Mọi hệ thống dự trù tương lai đều sở hữu những vùng bất định (Uncertainties). Kỹ thuật kiểm toán sai số bằng hàm phân lập (`print_worst_predictions`) đóng vòng khép của quy trình học.
*   **Thuật toán Sàng lọc (Outlier Isolation):** Tước lọc Top những trường hợp dự đoán lệch trục nghiêm trọng nhất ra một khoanh vùng độc lập.
*   **Học Máy Giới hạn (Physical Limitations):** Thông qua báo cáo phân tích ngoại lai, kỹ sư định luật hóa được nguyên căn hiện tượng "Thiên nga đen" - Khi độ mặn biến dị bởi một chuỗi trạm phát thủy điện bất ngờ thay đổi chế độ xả mà vệ tinh thượng nguồn không theo kịp hoặc một pha tương tác cực kỳ dị thường của đợt gió El Nino. Nó rèn luyện cho AI cách chốt chặn niềm tin (Confidence Bound) mỗi khi đối mặt với điều kiện khí hậu ngoài tập huấn tự nhiên.
