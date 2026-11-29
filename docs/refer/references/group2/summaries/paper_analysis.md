# Phân tích chi tiết các bài báo Nhóm 2 (Deep Learning và Neural Networks)

## 1. [Predicting saltwater intrusion in Modaomen waterway based on an integrated deep learning model]

**Bài toán:**
Cảnh báo sớm và dự đoán độ mặn theo giờ tại kênh Modaomen nhằm bảo vệ nguồn cung cấp nước ngọt cho các thành phố ven biển và hỗ trợ quyết định quản lý tài nguyên nước.

**Dataset:**
*   **Tên dataset:** Hệ thống quan trắc mạng lưới Modaomen Waterway.
*   **Quy mô:** Dữ liệu từ 3 trạm lấy nước ngọt (GC, PG, ZZT), với độ phân giải theo giờ từ tháng 10/2020 đến tháng 6/2022.
*   **Đặc điểm:** Bao gồm lưu lượng nước thượng nguồn, mực nước triều hạ nguồn và độ mặn. Tỷ lệ chia tập dữ liệu: 70% train, 30% validation.

**Phương pháp:** 
*   Các công nghệ được sử dụng: Long Short-Term Memory (LSTM), Gated Recurrent Units (GRU), Convolutional Neural Networks (CNN).
*   Sử dụng mô hình tích hợp (Integrated LSTM-GRU-CNN) thông qua lớp concatenate của Keras với hàm loss có trọng số.

**Cách hoạt động:**
*   Thu thập dữ liệu theo giờ về lưu lượng dòng chảy, mực nước biển và độ mặn.
*   Tiền xử lý: Chuẩn hóa dữ liệu, xử lý missing values.
*   Huấn luyện từng mô hình riêng biệt cho các khung thời gian 6h, 12h, và 24h.
*   Dự đoán: Đưa ra cảnh báo độ mặn cho 3 trạm trong nhiều khoảng thời gian trong tương lai.

**Kết quả:**
*   **Metric:** NSE (0.86 - 0.94), RMSE (51.56 - 639.88 mg/L), Precision, Accuracy.
*   **So sánh với baseline:** Mô hình tích hợp chính xác hơn 65% so với LSTM đơn lẻ tại dự báo 24h, và cải thiện 29% so với GRU tại dự báo 12h. Giảm 54.9% RMSE so với các mô hình độc lập.

**Điểm mạnh:**
*   Xử lý tốt với dữ liệu đầu vào hạn chế (chỉ 3 biến chính).
*   Đạt hiệu suất cao trong các dự báo trung hạn (12-24h).
*   Tính ứng dụng cao ở các vùng thiếu dữ liệu lịch sử dài.

**Hạn chế:**
*   Độ chính xác suy giảm rõ rệt khi dự báo xa hơn (24h trở lên do tích lũy sai số).
*   Hiệu suất không đồng đều ở các trạm lưu vực khác nhau.

**Insight rút ra:**
Dòng chảy thượng nguồn là yếu tố kiểm soát chính (40%), tiếp theo là biên độ triều (25%). Đối với các dự án thực tế, tích hợp nhiều mô hình mang lại sự ổn định và dự báo chính xác cao hơn là sử dụng các mô hình RNN đơn lẻ. Cần liên tục cập nhật dữ liệu để đồng hóa và tinh chỉnh model real-time.

---

## 2. [Attribution analysis and forecast of salinity intrusion in the Modaomen estuary of the Pearl River Delta]

**Bài toán:**
Phân tích mô hình không gian-thời gian của xâm nhập mặn, xác định các yếu tố truyền động (và độ trễ thời gian), và xây dựng mô hình dự đoán mức độ xâm nhập mặn trên nhiều trạm ở cửa sông.

**Dataset:**
*   **Tên dataset:** Modaomen (MDM) Waterway Multi-Station Network & Climate Index.
*   **Quy mô:** 6 trạm quan trắc tự động (mùa khô từ 10/2016 đến 3/2020) có dữ liệu hàng giờ; Dữ liệu khí hậu từ 1961-2020 (9 chỉ số).
*   **Đặc điểm:** Dữ liệu bao phủ toàn bộ vùng xâm nhập mặn. Sử dụng phương pháp nội suy MICE để xử lý dữ liệu khuyết (missing data 5-20%).

**Phương pháp:**
*   Phân tích: Empirical Orthogonal Function (EOF), Decision Tree (CART), Cross-wavelet transform.
*   Predictive models: LSTM và CNN. Cùng công nghệ data assimilation (MICE).

**Cách hoạt động:**
*   Tiền xử lý và gán nhãn dữ liệu khuyết bằng MICE.
*   Sử dụng EOF phân rã ma trận để rút trích các features (PC1 đại diện 89% variance).
*   Kết hợp chỉ số khí quyển bằng cross-wavelet transform.
*   Sử dụng LSTM/CNN dự báo trên PC1 với đầu vào là các đặc trưng có tính đến độ trễ: lưu lượng chảy (trễ 1 ngày), biên độ triều (trễ 3 ngày), gió (trễ 2 ngày).

**Kết quả:**
*   **Metric:** R² cho LSTM đạt 0.89 (dự báo 1 ngày), CNN đạt R²=0.73 (2 ngày) và R²=0.68 (3 ngày).
*   **So sánh với baseline:** Phương pháp Imputation với MICE (R²=0.993) tỏ ra vượt trội so với median filling (R²=0.947).

**Điểm mạnh:**
*   Khung PC1 unify 6 trạm lại thành một bài toán dự báo đơn trị hiệu quả.
*   Là bài báo đầu tiên liên kết với hoàn lưu khí quyển (atmospheric circulation) để đánh giá tác động xa.
*   Định lượng đo lường độ trễ thời gian - RẤT QUAN TRỌNG cho operational forecasting.

**Hạn chế:**
*   Dự báo ngắn hạn 2-3 ngày giảm dần độ chính xác.
*   Chỉ chú trọng chỉ số PC1 có thể làm mất thông tin đa trạm cục bộ (local variance).
*   Khó tổng quát hoá ra ngoài giai đoạn 2016-2020.

**Insight rút ra:**
Việc định lượng chính xác độ trễ của features (lag effects) trước khi đưa vào mô hình Deep Learning là chìa khoá để tăng cực đại R². Kỹ thuật EOF là phương pháp xuất sắc để thu nhỏ chiều không gian của bài toán cảnh báo nhiều trạm.

---

## 3. [Forecasting estuarine salt intrusion in the Rhine–Meuse delta using an LSTM model]

**Bài toán:**
Phát triển mô hình LSTM nhằm dự báo nồng độ chloride lên đến 7 ngày tại Krimpen aan den IJssel, hỗ trợ các quyết định quản lý điều hướng nước ngọt linh hoạt ở vùng hạ lưu sông phức tạp.

**Dataset:**
*   **Tên dataset:** Rhine-Meuse Delta (Nieuwe Maas/Hollandsche IJssel junction).
*   **Quy mô:** Khu vực rộng với 9 trạm đo (mực nước, lưu lượng chảy, gió lưu vực); Quan trắc trong 10 năm (2011-2020), tần suất hàng ngày.
*   **Đặc điểm:** Bộ dữ liệu ghi nhận giai đoạn cực đoan (đợt hạn hán lịch sử năm 2018).

**Phương pháp:**
*   Kiến trúc mạng Dual-stream LSTM (tách riêng nhánh cấu trúc chloride và các biến thủy lực).
*   Feature selection bằng thuật toán Boruta.
*   Ensemble learning với 15 thành viên (random initializations) để giảm thiểu độ lệch và đo lường không chắc chắn.

**Cách hoạt động:**
*   Tổng hợp dữ liệu thành daily min/mean/max, xử lý nhiễu khuyết trồi.
*   Sử dụng Boruta để rank đặc trưng quan trọng.
*   Train kiến trúc nhánh đôi LSTM (Time-steps: chloride t-4 đến t0; hydraulics t-4 đến t+1).
*   Sử dụng output dự báo t+1 làm feedback dự đoán chuỗi tiếp tục đến 7 ngày (rolling prediction).

**Kết quả:**
*   **Metric:** Training (RMSE < 25 mg/L, NSE > 0.85); Test (Rolling Precision 0.9 (1 ngày) giảm xuống 0.7 (7 ngày)).
*   **So sánh với baseline:** Thay thế mô hình vật lý SOBEK (8 phút chạy toàn delta) bằng LSTM (<13 giây), tăng cường vận hành real-time.

**Điểm mạnh:**
*   Vận hành cực nhanh (operational speed).
*   Cấu trúc Dual-stream giúp xử lý tách biệt tác động của hóa môi trường và thủy động lực học.
*   Feature selection trong sáng (minh chứng xả lũ ảnh hưởng áp đảo so với gió).
*   Mô hình Ensemble cung cấp ước lượng uncertainty chính xác.

**Hạn chế:**
*   Hệ thống thường đánh giá thấp các mức đỉnh (peak underestimation) do thiếu dữ liệu khắc nghiệt trong tập train (đỉnh 2018 chưa từng có tiền lệ).
*   Chưa phù hợp với mô phỏng tác động biến đổi khí hậu khắc nghiệt mới.

**Insight rút ra:**
Kiến trúc dual-stream rất hiệu quả để tách biệt features thủy văn và độ mặn. Sử dụng rolling forecast cần chấp nhận false-negative (underestimate peaks). Bắt buộc phải duy trì continuous training (retrain hàng năm) để model không bị "sốc" trước dữ liệu outlier chưa từng xuất hiện.

---

## 4. [GeoFUSE: An Efficient Surrogate Model for Seawater Intrusion Prediction and Uncertainty Reduction]

**Bài toán:**
Tăng cường khả năng dự báo cực nhanh (rapid prediction) và giảm mức độ không chắc chắn (uncertainty) cho sự xâm nhập mặn biển ở các tầng ngậm nước thông qua mô phỏng surrogate model.

**Dataset:**
*   **Tên dataset:** Beaver Creek Tidal Stream-Floodplain System (Washington State).
*   **Quy mô:** Dữ liệu tổng hợp từ giả lập và well monitoring thật (kỳ hạn 20 năm, 7260 ngày).
*   **Đặc điểm:** Bao gồm biến đổi boundary condition liên tục (thủy triều 15 phút, áp suất upland 30 phút). Các giếng khoan có quan trắc áp suất và độ mặn tổng hợp hỗn loạn. 

**Phương pháp:**
*   Công nghệ sử dụng: U-Net Fourier Neural Operator (U-FNO) với FFT layer + U-Net layer.
*   Triển khai Principal Component Analysis (PCA) trên mặt cắt 2D.
*   Đồng hóa dữ liệu Ensemble Smoother with Multiple Data Assimilation (ESMDA).

**Cách hoạt động:**
*   Dùng physics-based (PFLOTRAN) sinh ra tập data mồi (1500 realizations).
*   Train U-FNO surrogate model để mô phỏng tương tác vật lý.
*   Sử dụng U-FNO để inference phân tích 400 models dự đoán trên PCA features.
*   Qua ESMDA đồng hoá dữ liệu giếng hiện trạng với noise để ra dự báo hậu nghiệm cho 20 năm.

**Kết quả:**
*   **Metric:** Salinity MAE ~ 0.061 PSU, R² = 0.9955 cho bài toán thủy động lực học.
*   **So sánh với baseline:** Nhanh hơn 360,000 lần so với Forward simulation vật lí cổ điển. GeoFUSE tăng tốc gấp 1000 lần so với ESMDA bằng physics giải thuật, với độ sai số cực thấp.

**Điểm mạnh:**
*   Kiến trúc đỉnh cao: Đột phá tốc độ vận hành nhờ deep neural operator.
*   Giảm thiểu uncertainty từ prior -> posterior tới 50-80%.
*   Độ chuẩn xác ấn tượng đối với mô phỏng không gian đa chiều trong thời gian siêu dài.

**Hạn chế:**
*   Chi phí setup ban đầu cực tốn: 2250 giờ tính toán của machine để sinh data.
*   Model chỉ giới hạn tốt trên boundary training, khả năng tóm lược ngoài (extrapolation) các cú sốc khí hậu lạ bị hạn chế.

**Insight rút ra:**
Neural Operators (FNO) là "quái vật" cho phép mô hình hóa trơn tru các vật lý phức tạp của xâm nhập mặn (mối quan hệ không gian-thời gian), thay thế hiệu quả các phần mềm mô phỏng vật lý chậm chạp. Trong các hệ thống Production yêu cầu real-time spatial analysis, nên cân nhắc dùng Surrogate Deep Learning (như U-Net/FNO) kết hợp với data assimilation (ESMDA) để liên tục fix lỗi model bằng dữ liệu IoT từ sensor theo thời gian thực.