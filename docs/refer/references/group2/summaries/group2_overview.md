# Tổng quan Nhóm 2: Ứng dụng chuyên sâu kiến trúc Deep Learning và Neural Networks

## 1. Tổng quan nhóm
*   **Giải quyết vấn đề gì trong bài toán dự đoán xâm nhập mặn?**
    Nhóm này tập trung giải quyết bài toán cốt lõi là làm thế nào để dự báo nhanh chóng, chính xác diễn biến và tác động của xâm nhập mặn trong không gian và thời gian từ ngắn hạn (giờ/ngày) đến siêu dài hạn (20 năm). Đặc biệt là xử lý sự phức tạp phi tuyến tính của động lực học cửa sông/tầng chứa nước (ảnh hưởng từ thủy triều, lưu lượng xả, gió và yếu tố biến đổi khí hậu).
*   **Tại sao hướng tiếp cận này quan trọng?** 
    Dự báo xâm nhập mặn cần kịp thời để cơ quan quản lý đóng/mở đập giữ nước ngọt (Water Management). Mô hình vật lý truyền thống (physics-based như PFLOTRAN, SOBEK) tốn hàng giờ đến hàng ngày để chạy. Deep Learning giải quyết được rào cản thời gian tính toán (ví dụ: dự đoán từ vài giây đến dưới 1 phút) mà vẫn giữ được độ chính xác tiệm cận.
*   **Giải quyết điểm yếu nào của các hướng khác?**
    Khắc phục được điểm yếu của các thống kê truyền thống bằng cách khả năng học chuỗi thời gian (Memory/Lag effects) và độ phân giải không gian cao (Spatial dependencies). Đồng thời Deep Learning ít bị phụ thuộc vào việc phải xây dựng lưới địa hình và các hệ phương trình vi phân quá phức tạp như thủy lực học cổ điển.

## 2. So sánh trong nội bộ nhóm
*   **Các hướng tiếp cận khác nhau trong nhóm:**
    *   *Mô hình chuỗi thời gian (Time-series) đơn thuần:* Ứng dụng LSTM/GRU để phân tích chuỗi dữ liệu 1D từ các trạm đo đạc riêng lẻ (Paper 3). Tập trung dự báo lăn (rolling prediction) dựa trên input trễ (lagged inputs).
    *   *Mô hình tích hợp Không gian - Thời gian (Spatiotemporal):* Tích hợp LSTM + CNN để vừa nắm bắt đặc tính quá khứ vừa bắt được liên kết không gian học từ các mạng lưới trạm khác nhau hoặc phân rã EOF (Paper 1 & Paper 2).
    *   *Surrogate Model (Physics-Informed/Neural Operator):* Sử dụng U-Net Fourier Neural Operator (U-FNO) nhằm thay thế hoàn toàn máy mô phỏng vật lý 2D. Kết hợp với data assimilation (ESMDA) để tạo lập cảnh báo không gian liên tục (Paper 4 - GeoFUSE)
*   **Paper nào mạnh nhất? Vì sao?**
    **Paper 4 (GeoFUSE - Mạng U-FNO kết hợp ESMDA)** là nghiên cứu đột phá và mạnh nhất về mặt kiến trúc. Lý do: Nó không chỉ dự báo point-based (tại 1 điểm trạm) như LSTM, mà dự báo toàn bộ trường không gian mô phỏng (spatial field). Nó tăng tốc quá trình đồng hóa dữ liệu và dự báo ensemble lên 360,000 lần so với vật lý truyền thống, cung cấp định lượng rủi ro (Uncertainty Quantification) – điều cực kì hiếm thấy ở các mô hình Deep Learning thông thường.
*   **Trade-off giữa các phương pháp:**
    *   *LSTM/GRU (Dự báo điểm trạm):* Dễ train, ít tốn tài nguyên ban đầu, nhưng không cung cấp bản đồ xâm nhập mặn cục bộ và dễ bị lệch tín hiệu cực đoan (outliers/peaks).
    *   *U-FNO/CNN Surrogate:* Chi phí tạo dữ liệu train cực kỳ đắt đỏ (cần chạy model vật lý hàng ngàn giờ học), nhưng khi inference thì siêu nhanh và cho ra bức tranh toàn cảnh (2D/3D).

## 3. Pattern chung rút ra
*   **Dataset thường có đặc điểm gì?**
    *   *Đa đa dạng dạng biến (Multivariate):* Lưu lượng nước thượng nguồn (Runoff), Mực nước biển/Biên độ triều (Tidal range), Vận tốc/hướng gió, và Nồng độ Salinity/Chloride.
    *   *Tính chu kỳ & độ trễ:* Biến động mạnh theo chu kỳ triều cường/kém và theo mùa. Độ trễ tác động của lưu lượng/triều tới độ mặn thường kéo dài từ 1 ngày (Lag-1) tới 4 ngày (Lag-4).
    *   *Thiếu dữ liệu cực tiểu/cực đại:* Dữ liệu lịch sử thường hiếm các sự kiện cực đoan khốc liệt (hạn hán nặng), dẫn đến thiếu mẫu train đại diện.
*   **Feature quan trọng nhất là gì?**
    Lưu lượng nước thượng nguồn (River Discharge/Runoff) luôn là yếu tố thống trị cấu trúc (thường chiếm >40% trọng số), tiếp sau đó mới tới Mực nước triều biên biển (~25%).
*   **Mô hình nào đang chiếm ưu thế?**
    Kiến trúc **LSTM hybrid** (Kết hợp cùng CNN, GRU, hay Attention/EOF) đang là vua cho bài toán Time-series operation ở các trạm cố định. Bắt đầu nhen nhóm xu hướng **Neural Operator (U-FNO)** cho việc lập bản đồ 2D.
*   **Những assumption nguy hiểm (bias, overfitting…):**
    *   *Stationarity bias:* Giả định rằng xu hướng khí hậu/nhiệt độ trong tương lai giống hệt tập train 5-10 năm trước. Thực tế BĐKH gây ra hạn hán trầm trọng lạ thường làm mo-del DL sập nguồn (ví dụ Peak underestimation ở dòng Rhine-Meuse).
    *   *Overfitting Error Propagation:* Khi dùng "rolling forecast" (dự đoán xoay vòng qua từng ngày để dự báo cho ngày t+7), sai số của ngày t+1 tích lũy theo cấp số nhân dẫn đến t+7 bay xa khỏi thực tế.

## 4. Ứng dụng cho project Dự đoán Xâm nhập mặn
*   **Nếu build hệ thống thật, nên chọn hướng nào?**
    Tuỳ thuộc vào mục đích của người dùng cuối (End-users):
    *   *Tactical (Điều tiết đập đóng mở hàng ngày):* Chọn mô hình tích hợp **LSTM/CNN-LSTM** sử dụng luồng dữ liệu kép (Dual-stream architecture tách biến thủy văn và độ mặn riêng) để dự báo ngắn hạn 6h - 24h hoặc 1-3 ngày.
    *   *Strategic (Lập kế hoạch dài hạn/Mapping 2D):* Áp dụng **Surrogate Model (U-Net hoặc FNO)** kết hợp Data Assimilation, cho phép sinh kịch bản ngẫu nhiên 20 năm dựa trên ảnh hưởng diễn biến biến đổi khí hậu (ESMDA assimilation).
*   **Nên tránh gì?**
    *   Tránh dự báo quá dài (> 1 tuần) bằng mô hình RNN thuần túy kiểu rolling-prediction dự báo điểm trạm vì sai số tích lũy rất cao.
    *   Không được dự báo peak extremes nếu dữ liệu extreme (như hạn đợt El-nino) chưa hề có mặt trong training data. Nếu muốn bắt đỉnh mặn (salinity peaks), bắt buộc làm augmentation dữ liệu hoặc retraining hàng năm với mẫu mới nhất.
*   **Gợi ý kiến trúc hệ thống:**
    1.  *Data Pipeline:* Thu thập real-time lưu lượng (trễ 1 ngày), triều cường (trễ 3 ngày) -> Làm sạch bằng MICE (Multiple Imputation).
    2.  *Feature Engineering:* Giảm chiều bằng PCA/EOF cho cụm trạm đo, hoặc dùng thuật toán Boruta chọn Lag steps phù hợp.
    3.  *Model:* Ensemble Deep Models. Training đa luồng nhánh (Multi-head CNN cho không gian - LSTM cho chuỗi thời gian). 
    4.  *Post-Processing:* Data Assimilation (Kalman Filter hoặc ESMDA) để cập nhật độ mặn quan trắc chéo từ IoT sensors vào sửa kết quả model.

## 5. Research Gap
*   **Những vấn đề chưa được giải quyết:**
    *   *Thiếu hụt dữ liệu mô phỏng cực đoan:* Đa phần các mô hình DL hiện tại bám theo lịch sử, khi gặp Black-swan climate events (Sự cố thiên nga đen) thì fail.
    *   *Tính giải thích (Explainable AI - XAI):* Các mô hình còn ở hộp đen, các nhà quản lý chưa thể tin tưởng tuyệt đối 100% nếu DL không cho thấy lý do định lượng (vật lý) sau quyết định.
    *   *Kết nối giữa Deep Learning với Physics-based Modeling (Hybrid modeling).*
*   **Ý tưởng có thể phát triển thành đề tài:**
    *   Khắc phục "tích luỹ sai số lăn" (rolling error propagation): Sử dụng Physics-Informed Neural Networks (PINNs) – Đưa phương trình bảo toàn khối lượng chất tan (Mass Balance loss) vào làm Loss function của hàm LSTM để giới hạn việc dự đoán sai/vọt lố.
    *   Dự báo kết hợp Multi-task Learning: Vừa dự báo độ mặn Salinity, vừa đồng thời dự báo Mực nước và Tốc độ dòng chảy (Discharge) trong cùng một chu trình (Shared weights).
    *   Attention-based Graph Neural Networks (GNN): Dùng mạng đồ thị để mô phỏng tương tác mạng lưới chằng chịt của các nhánh hệ thống cửa sông (Estuary networks) thay vì EOF truyền thống.