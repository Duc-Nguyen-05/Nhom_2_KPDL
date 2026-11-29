# QUY TRÌNH XÂY DỰNG VÀ ĐÁNH GIÁ MÔ HÌNH DỰ BÁO XÂM NHẬP MẶN

Dựa trên cơ sở lý thuyết động lực học sông ngòi và các kỹ thuật máy học tiên tiến, quy trình xây dựng hệ thống dự báo xâm nhập mặn vùng Đồng bằng sông Cửu Long (ĐBSCL) được thiết kế qua 5 giai đoạn chặt chẽ. Trọng tâm của quy trình là phương pháp tiếp cận **Physically-Informed AI** (AI tích hợp tri thức vật lý) và kiến trúc **Lai kép (Hybrid Architecture)** nhằm giải quyết đặc thù dữ liệu nhiễu và bùng nổ điểm không (zero-inflated).

---

## GIAI ĐOẠN 1: THU THẬP VÀ KHÁM PHÁ DỮ LIỆU (DATA COLLECTION)

Mục tiêu của giai đoạn này là xây dựng bộ cơ sở dữ liệu định hình tương tác giữa lực đẩy từ biển (thủy triều) và lực cản từ lục địa (lưu lượng thượng nguồn).

- **Phạm vi không gian và thời gian:**
  - Tập trung vào các tháng mùa khô (tháng 3 đến tháng 6) trong giai đoạn 2016-2022 (loại trừ năm 2018 do biến động dữ liệu).
  - Trạm đầu nguồn lõi: Trạm Tân Châu (đại diện cho áp lực dòng chảy sông Mekong).
  - Trạm hạ lưu/ven biển: Các trạm đo mặn dọc các nhánh sông chính.
- **Các thông số thu thập chính:**
  - *Thủy - động lực học:* Mực nước (Tân Châu), Độ mặn ($S$), Nồng độ Chloride ($Cl^-$), Chất rắn lơ lửng (TSS).
  - *Địa hình - Không gian:* Tọa độ (Vĩ độ, Kinh độ), Cao độ tuyệt đối (Z.Elev).
- **Thách thức dữ liệu:** Dữ liệu thực địa đặc trưng bởi sự đứt gãy, nhiễu cảm biến và tính chất *zero-inflated* (tỷ lệ lớn các quan trắc trả về giá trị 0‰ do phần lớn thời gian các trạm nằm trong vùng nước ngọt).

---

## GIAI ĐOẠN 2: TIỀN XỬ LÝ TÍCH HỢP TRI THỨC VẬT LÝ (PREPROCESSING)

Không sử dụng các thuật toán điền khuyết toán học thông thường (như Mean/Median) có thể làm mất đi tính biến động tự nhiên, quy trình này lồng ghép trực tiếp quy luật thủy văn để làm sạch dữ liệu:

1. **Làm sạch bằng Logic Vật lý (Sanity Check):** 
   - Kiểm tra chéo giữa nồng độ mặn và Chloride. Loại bỏ các bản ghi mâu thuẫn (ví dụ: có độ mặn nhưng $Cl^- = 0$ và ngược lại) bằng cách chuyển thành giá trị khuyết (NaN).
2. **Nội suy chéo theo Hệ thức Knudsen:**
   - Dựa trên đặc trưng nước lợ vùng cửa sông, áp dụng công thức $S = 1.80665 \times Cl^-$ để khôi phục chính xác các giá trị độ mặn bị thiếu nếu dữ liệu Chloride khả dụng (hoặc ngược lại).
3. **Điền khuyết bằng thuật toán Stochastic PMM-KNN:**
   - Áp dụng cho chuỗi đứt gãy mực nước Tân Châu. Thay vì nội suy tuyến tính gây làm phẳng đồ thị (flatlining), thuật toán sử dụng So khớp Trung bình Dự đoán ngẫu nhiên kết hợp K-láng giềng gần nhất để lấy mẫu. Phương pháp này bảo toàn nguyên vẹn phương sai và cấu trúc đa đỉnh của dao động triều tự nhiên.

---

## GIAI ĐOẠN 3: KỸ THUẬT VÀ CHỌN LỌC ĐẶC TRƯNG (FEATURE ENGINEERING)

Trích xuất các đặc trưng phản ánh động lực học lan truyền mặn để hệ thống máy học có thể "hiểu" được không gian và thời gian.

1. **Trích xuất Đặc trưng (Feature Engineering):**
   - **Nhóm Không gian:** Tính khoảng cách Haversine từ trạm đến cửa biển và đến Tân Châu, kết hợp với *hệ số uốn khúc sông (1.3)* để phản ánh đúng chiều dài di chuyển của dòng chảy.
   - **Nhóm Thời gian (Cyclical):** Sử dụng hàm lượng giác $Sin/Cos$ để mã hóa ngày và tháng, giúp mô hình nhận diện mượt mà chu kỳ mùa vụ.
   - **Nhóm Biến trễ & Thống kê trượt (Lags & Rolling):** Khởi tạo các biến trễ mực nước Tân Châu (từ 1 đến 7 ngày) để mô phỏng thời gian nước lan truyền về hạ lưu. Tính toán các thống kê cửa sổ 7 ngày (Mean, Std, Max) để mô hình nắm bắt quán tính dòng chảy.
   - **Nhóm Dị thường (Anomaly):** Lấy giá trị mực nước hiện tại trừ đi trung bình lịch sử cùng kỳ để làm nổi bật các sự kiện sốc nén (hạn hán, xả lũ đập).
   - **Nhóm Tương tác Động lực học:** Tỷ lệ giữa Khoảng cách ra biển và Áp lực dị thường mực nước Tân Châu để lượng hóa sự giằng co mặn - ngọt.
2. **Chọn lọc Đặc trưng (Feature Selection):**
   - Đánh giá đồng thời qua Tương quan Spearman (tuyến tính) và Độ quan trọng của XGBoost (Information Gain - phi tuyến).
   - XGBoost đã tự động chọn lọc thông minh: Giữ lại các mốc thời gian cốt lõi (Lag 1, 2 cho thượng nguồn; Lag 4-7 cho hạ lưu) và loại bỏ các trễ trung gian để tránh đa cộng tuyến. Vĩ độ và biến dị thường (Anomaly) được đánh giá là những yếu tố định đoạt ranh giới mặn.

---

## GIAI ĐOẠN 4: KIẾN TRÚC MÔ HÌNH LAI KÉP (HYBRID ARCHITECTURE)

Để giải quyết bản chất *bùng nổ điểm không (zero-inflated)* của chuỗi độ mặn, mô hình được thiết kế chia tách thành hai bài toán nối tiếp nhau thông qua cơ chế **Probability Stacking** và **Rào chắn Logic**.

### Bài toán 1: "Người gác cổng" - Mô hình Phân loại (Classification)
- **Nhiệm vụ:** Nhận diện và cảnh báo sớm nguy cơ có hay không sự xuất hiện của nước mặn ($P(S \ge 0.5‰)$).
- **Cơ chế:** Sử dụng thuật toán phân loại (Classifier) để sàng lọc. Áp dụng trọng số bù trừ động để xử lý tình trạng mất cân bằng dữ liệu (giữa ngày ngọt và ngày mặn).
- **Đầu ra:** Xác suất rủi ro mặn ($P_{salty}$). Xác suất này được dùng làm rào chắn logic và làm "đặc trưng mồi" cho Bài toán 2.

### Bài toán 2: "Định lượng cực đoan" - Mô hình Hồi quy (Regression)
- **Nhiệm vụ:** Dự báo chính xác nồng độ mặn ($E[S | S \ge 0.5‰]$) một khi rủi ro đã được xác nhận.
- **Cơ chế:** Bộ hồi quy *chỉ được huấn luyện* trên các tập dữ liệu có độ mặn thực sự. Áp dụng kỹ thuật **Phạt trọng số (Sample Weights)** lấy nồng độ mặn làm trọng số, ép thuật toán phải bám sát các đỉnh mặn cực đoan thay vì dự báo an toàn ở mức trung bình.
- **Đầu ra:** Giá trị nồng độ mặn thô (‰).

### Cơ chế Hợp nhất (Rào chắn logic):
Kết quả dự báo cuối cùng là tích hợp chuỗi Markov:
- Nếu Bộ phân loại cảnh báo an toàn: Nồng độ mặn tự động ép về $0‰$.
- Nếu Bộ phân loại kích hoạt nguy cơ: Trả về giá trị nồng độ mặn của Bộ hồi quy.

---

## GIAI ĐOẠN 5: ĐÁNH GIÁ VÀ LỰA CHỌN MÔ HÌNH (EVALUATION)

Nghiên cứu sử dụng 2 nhóm chỉ số: Phân lớp (Balanced Accuracy, MCC) và Hồi quy ($R^2$, MAE) để kiểm định 3 cấu hình kiến trúc lai.

| Cấu trúc (Phân loại + Hồi quy) | Balanced Accuracy | MCC | $R^2$ Tổng thể | MAE Tổng thể (‰) | Đánh giá năng lực thực tế |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **XGBoost + XGBoost (Được chọn)** | **0.9357** | **0.8675** | **0.7683** | **2.0748** | **Xuất sắc toàn diện.** Lớp gác cổng tĩnh lặng tuyệt đối ở vùng nước ngọt (không cảnh báo giả). Lớp hồi quy bám sát sắc nét các đỉnh mặn cực đoan (lên tới 35-38‰) mà không có hiện tượng trễ pha thời gian. |
| **CatBoost + XGBoost** | 0.9287 | 0.8569 | 0.7645 | 2.0768 | Tốt nhưng lớp gác cổng CatBoost thiếu nhạy bén với dữ liệu số thực, để lọt nhiễu tạo ra sóng ảo ở vùng nước ngọt ($10-15‰$). |
| **Logistic Regression + XGBoost** | 0.8131 | 0.6333 | 0.7070 | 2.3821 | Thất bại ở khâu gác cổng. Đường ranh giới tuyến tính không bắt được tương tác phức tạp, sinh ra nhiễu ảo dày đặc dù lớp XGBoost phía sau vẫn khớp đỉnh tốt. |

**Kết luận:** Cấu trúc đồng nhất **XGBoost + XGBoost** được chính thức lựa chọn để triển khai thực tế. Nó thỏa mãn hai tiêu chí sống còn của cảnh báo thiên tai: Sự tĩnh lặng tuyệt đối ở vùng an toàn và độ nhạy bén cao ở các đỉnh mặn cực đoan.
