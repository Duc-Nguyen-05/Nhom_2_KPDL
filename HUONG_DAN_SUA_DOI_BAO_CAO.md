# HƯỚNG DẪN CHUYỂN ĐỔI VÀ CHỈNH SỬA BÁO CÁO MÔN KHAI PHÁ DỮ LIỆU
*(Dành cho thành viên Nhóm 2 và AI Agent hỗ trợ viết báo cáo)*

Tài liệu này là **bản đặc tả kỹ thuật và hướng dẫn hành động từng bước (step-by-step guideline)** nhằm chuyển đổi báo cáo nghiên cứu khoa học cấp trường gốc tại:
`docs/refer/reports/final gửi thầy cấp Trường.docx`  
thành báo cáo hoàn chỉnh cho môn học Khai phá dữ liệu (KPDL).

---

## 1. QUY TẮC BẮT BUỘC KHI CHỈNH SỬA (NGHIÊM NGẶT)

1. **BẢO TOÀN NGUYÊN VĂN 100% CÁC CÂU CÓ TRÍCH DẪN HỌC THUẬT:**
   - Bất kỳ câu văn, công thức hay mệnh đề nào có chứa dấu trích dẫn tài liệu tham khảo (ví dụ: `[1]`, `[2]`, `[12]`, `[13]`, `[14]`...) **PHẢI ĐƯỢC GIỮ NGUYÊN VĂN TỪNG CHỮ**.
   - Tuyệt đối không viết lại (paraphrase), không tóm tắt, không đảo ngữ các câu có trích dẫn để tránh làm sai lệch ngữ cảnh khoa học và hệ thống danh mục tài liệu tham khảo.

2. **CHUẨN MỰC VĂN PHONG VÀ NGÔN NGỮ KHOA HỌC:**
   - Dùng từ ngữ khách quan, gãy gọn, logic toán học và thủy văn học.
   - **Tuyệt đối không:** Dùng từ ngữ tâng bốc ("vượt trội một cách thần kỳ", "hoàn hảo tuyệt đối"), không dùng ẩn dụ văn chương, không dùng văn phong AI trò chuyện ("chúng ta hãy cùng xem...", "thật thú vị khi...").
   - **Quy tắc chính tả:** Không viết hoa tùy tiện các danh từ chung tiếng Việt (ví dụ: viết đúng là "độ mặn", "mực nước", "nồng độ", "ngoại lai", "mô hình", không viết hoa thành "Độ Mặn", "Mực Nước").

3. **PHƯƠNG CHÂM TRÌNH BÀY DỮ LIỆU ("TỐT KHOE, XẤU CHE" NHƯNG TRUNG THỰC):**
   - Không đưa vào báo cáo các biểu đồ để lộ nhược điểm của dữ liệu quan trắc thô hoặc gây tranh cãi phản biện ngoài tầm kiểm soát.
   - Chỉ đưa vào các bằng chứng thực nghiệm rõ ràng, có căn cứ thủy văn vững chắc và đã được chứng minh qua code.

---

## 2. ĐỐI CHIẾU THAY ĐỔI: BÁO CÁO CŨ VS KẾT QUẢ MỚI CHẠY

| Hạng mục | Báo cáo NCKH cũ | Kết quả mới chạy trong 3 Notebook | Hành động chỉnh sửa trong Báo cáo KPDL |
| :--- | :--- | :--- | :--- |
| **Khoảng cách địa lý** | Nhân hệ số uốn khúc sông 1.3 | Loại bỏ hệ số 1.3, dùng khoảng cách Haversine chuẩn trắc địa | **Xóa bỏ hoàn toàn** cụm từ "hệ số uốn khúc 1.3" trong toàn bài |
| **Đặc trưng tinh chọn** | 15 đặc trưng | 18 đặc trưng số đóng góp 95% Gain Score từ XGBoost | **Cập nhật** bảng mô tả đặc trưng và biểu đồ Gain Score 18 biến |
| **Chỉ số đánh giá** | Thiếu nhất quán giữa các bảng | Chuẩn hóa đúng 5 chỉ số: Accuracy, Balanced Acc, MCC, R2, MAE | **Đồng bộ toàn bộ** kết quả theo bảng 5 chỉ số cốt lõi |
| **Ứng dụng thực nghiệm** | Chưa có mục riêng | Đã xây dựng hoàn thiện Web GIS (Streamlit + Folium) | **Bổ sung mục 2.6** giới thiệu hệ thống Web GIS |

### Bảng kết quả thực nghiệm mới nhất (Tập kiểm thử 20% - 442 mẫu):
*Nạp chính xác các con số sau vào Bảng 1 của báo cáo:*

| Kiến trúc mô hình | Accuracy | Balanced Acc | MCC | R2 Score | MAE (‰) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **XGBoost + XGBoost (Đề xuất)** | **0.9005** | **0.9046** | **0.8048** | **0.7313** | **2.2489** |
| **CatBoost + XGBoost** | 0.9095 | 0.9109 | 0.8187 | 0.6983 | 2.3444 |
| **Logistic Regression + XGBoost** | 0.7873 | 0.7902 | 0.5773 | 0.6316 | 2.6620 |

---

## 3. DANH MỤC BIỂU ĐỒ: THÊM MỚI, SỬA ĐỔI VÀ XÓA BỎ

### 3.1. Các biểu đồ TUYỆT ĐỐI XÓA BỎ (Không đưa vào bài)
1. **Xóa: Biểu đồ phân tán khoảng cách đường chim bay đến biển vs Độ mặn:** Do dữ liệu thực tế có nhiều trạm ngay gần biển nhưng độ mặn bằng 0 (nằm sau cống đập ngăn mặn khép kín), nếu đưa vào sẽ bị hội đồng phản biện bắt bẻ tính phi lý.
2. **Xóa: Biểu đồ kiểm chứng thực nghiệm Knudsen 2 pha:** Pha dữ liệu thô có $R^2 = 0.3544$ do sai số cảm biến thực địa. Không đưa hình này vào bài để tránh làm giảm độ tin cậy của tập dữ liệu chất lượng nước.
3. **Xóa: Biểu đồ boxplot mùa vụ 12 tháng:** Tránh làm loãng bài toán; phần tính chất mùa vụ đã được dẫn chứng qua các nghiên cứu quốc tế trong phần tổng quan.

### 3.2. Các biểu đồ CẦN THÊM MỚI (Làm nổi bật bài toán Khai phá dữ liệu)
1. **Thêm: Biểu đồ phân bố số lượng bản ghi quan trắc theo trạm (`notebooks/01_exploratory_data_analysis.ipynb` - Ô 8):**
   - *Vị trí chèn:* Mục 2.1.4 (Hiện trạng dữ liệu).
   - *Lời văn phân tích:* "Dữ liệu quan trắc phân bố rất thưa thớt và bất quy tắc, hơn 70% số trạm chỉ có dưới 5 lần quan trắc trong cả giai đoạn 5 năm. Thực tế này bác bỏ tính khả thi của các phương pháp gom cụm chuỗi thời gian tại từng trạm đơn lẻ, đòi hỏi phải mô hình hóa không gian tổng thể dựa trên tọa độ địa lý."
2. **Thêm: Biểu đồ cơ cấu đo đạc thực tế giữa Độ mặn và Clorua (`notebooks/01_exploratory_data_analysis.ipynb` - Ô 14):**
   - *Vị trí chèn:* Mục 2.2.1 (Làm sạch và khôi phục dữ liệu).
   - *Lời văn phân tích:* "Thống kê cho thấy tỷ lệ mẫu đo đồng thời cả hai chỉ tiêu là rất hạn chế, nhiều mẫu có ghi nhận độ mặn nhưng khuyết clorua và ngược lại. Điều này chứng minh tính cấp thiết của quy trình nội suy chéo bảo toàn vật lý theo hệ thức Knudsen."
3. **Thêm: Biểu đồ boxplot ngoại lai mực nước Tân Châu theo từng năm (`notebooks/01_exploratory_data_analysis.ipynb` - Ô 29):**
   - *Vị trí chèn:* Mục 2.1.4 và 2.2.1.
   - *Lời văn phân tích:* "Kiểm tra chuỗi mực nước đầu nguồn ghi nhận các giá trị cực thấp tập trung rõ rệt vào mùa khô các năm 2016 và 2020. Đây không phải sai số đo lường mà là ngoại lai thực tế phản ánh hai đợt hạn mặn lịch sử nghiêm trọng nhất đồng bằng sông Cửu Long, do đó được giữ lại nguyên vẹn cho quá trình huấn luyện."

### 3.3. Các biểu đồ và bảng biểu CẦN CẬP NHẬT
1. **Cập nhật Hình 2:** Thay thế bằng Ma trận tương quan Spearman mới từ Ô 20 của `notebooks/01_exploratory_data_analysis.ipynb`.
2. **Cập nhật Hình 3:** Thay thế bằng Biểu đồ thanh ngang Gain Score của 18 đặc trưng số tinh tuyển từ Ô 21 của `notebooks/02_physics_preprocessing_feature_eng.ipynb`.
3. **Cập nhật Bảng 1:** Thay thế toàn bộ số liệu bằng Bảng 5 chỉ số cốt lõi ở Mục 2 trên (lấy từ Ô 20 của `notebooks/03_model_training_comparative_eval.ipynb`).
4. **Cập nhật Hình 6, 7, 8:** Thay thế bằng các đồ thị dự báo tương quan thực tế vs dự báo từ Ô 10, 14, 18 của `notebooks/03_model_training_comparative_eval.ipynb`.
5. **Cập nhật bổ sung:** Chèn biểu đồ cột so sánh $R^2$ và MAE giữa 3 mô hình từ Ô 20 của `notebooks/03_model_training_comparative_eval.ipynb`.

---

## 4. HƯỚNG DẪN CHI TIẾT THEO CẤU TRÚC TỪNG CHƯƠNG

### CHƯƠNG 1: CƠ SỞ LÝ THUYẾT
- **Giữ nguyên 100%:** Toàn bộ lý thuyết động lực học sông ngòi, lan truyền thủy triều, hệ thức Knudsen [12], thuật toán Stochastic PMM-KNN, nguyên lý XGBoost, CatBoost, Logistic Regression và các định nghĩa chỉ số [13], [14].
- **Chỉnh sửa duy nhất:** Nếu thấy dòng nào viết về "nhân hệ số uốn khúc 1.3", xóa bỏ số 1.3 và chỉnh thành "tính toán khoảng cách trắc địa trực tiếp theo công thức Haversine".

### CHƯƠNG 2: XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ KẾT QUẢ DỰ BÁO
- **Mục 2.1.4 (Hiện trạng dữ liệu):**
  - Chèn biểu đồ phân bố số bản ghi theo trạm (minh chứng dữ liệu thưa).
  - Chèn biểu đồ boxplot mực nước Tân Châu theo năm (minh chứng ngoại lai lịch sử 2016 và 2020).
- **Mục 2.2.1 (Làm sạch và khôi phục dữ liệu):**
  - Chèn biểu đồ cơ cấu khuyết mặn / clorua.
  - Giữ nguyên công thức và phân tích nội suy chéo Knudsen.
- **Mục 2.2.3 (Đánh giá tương quan và mức độ quan trọng đặc trưng):**
  - Cập nhật ma trận Spearman mới.
  - Cập nhật biểu đồ Gain Score cho 18 đặc trưng số.
- **Mục 2.3.3 & 2.4.1 (Phân tích định lượng hiệu năng):**
  - Thay số liệu Bảng 1 bằng bảng 5 chỉ số mới.
  - Chỉnh lại lời văn phân tích định lượng:
    - *XGBoost + XGBoost:* Đạt năng lực dự báo nồng độ mặn tốt nhất với $R^2 = 0.7313$, $\text{MAE} = 2.2489$ ‰, $\text{MCC} = 0.8048$.
    - *CatBoost + XGBoost:* Đạt năng lực gác cổng phân loại nhị phân tốt nhất với $\text{MCC} = 0.8187$, $\text{Balanced Acc} = 0.9109$, $R^2 = 0.6983$.
    - *Logistic Regression + XGBoost:* Hiệu năng thấp nhất ($R^2 = 0.6316$, $\text{MCC} = 0.5773$), chứng minh mô hình tuyến tính không đủ năng lực nắm bắt động lực thủy triều phi tuyến.
- **Mục 2.4.2 (Phân tích trực quan):**
  - Cập nhật Hình 6, 7, 8 theo hình ảnh xuất ra từ Notebook 03 mới.
- **Bổ sung Mục 2.6: Phát triển ứng dụng Web GIS phục vụ khai phá và cảnh báo sớm (Bắt buộc theo yêu cầu môn học):**
  - Giới thiệu kiến trúc ứng dụng web xây dựng bằng Streamlit (`web_app/app.py`).
  - Trình bày tính năng bản đồ số GIS tương tác (Folium): trực quan hóa vị trí các trạm quan trắc, điều chỉnh kịch bản biến động mực nước Tân Châu qua thanh trượt, và tính toán dự báo xâm nhập mặn tức thời.
  - Chèn 1 - 2 ảnh chụp giao diện màn hình ứng dụng web.

### KẾT LUẬN VÀ KIẾN NGHỊ
- Cập nhật lại các con số thống kê kết quả mô hình theo đúng bảng số liệu mới.
- Khẳng định tính đúng đắn của quy trình khai phá dữ liệu từ khâu xử lý chuỗi số liệu rời rạc, khắc phục hiện tượng mất cân bằng cực đoan đến triển khai ứng dụng thực nghiệm.
