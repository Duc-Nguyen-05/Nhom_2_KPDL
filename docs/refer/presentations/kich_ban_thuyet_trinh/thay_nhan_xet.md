# BIÊN BẢN GÓP Ý TỪ GIẢNG VIÊN HƯỚNG DẪN (DÀNH CHO NỘI BỘ NHÓM)

> **Tình huống:** Ghi nhận sau buổi thuyết trình tập duyệt của Nguyên với Thầy.
> **Tóm tắt tinh thần chung:** Thầy đánh giá hướng đi của đề tài ổn, đặc biệt phần thu thập dữ liệu và tích hợp tri thức vật lý là điểm sáng. Tuy nhiên, cách làm slide và cách trình bày đang làm lu mờ kết quả đạt được. Nhóm cần đập đi xây lại cấu trúc Slide và kịch bản nói để nêu bật được trọng tâm.

## 1. Về cá nhân trình bày (Nguyên)
- Thuyết trình đang có vấn đề: nói chi tiết quá dẫn đến dài dòng, thiếu sự mạch lạc.
- Việc phân bổ nội dung chưa hợp lý: có những thứ cần nói thì lại không nói rõ.

## 2. Về Nội dung và Cách truyền đạt
- Tránh sử dụng những từ khóa khó hiểu, cũng như những từ ngữ thể hiện sự tự tin quá mức.
- Phải nói nhiều nhất ở những phần mà mình tâm đắc nhất, làm kỹ nhất (ví dụ: điểm mạnh của đề tài là ở bước thu thập data, tích hợp tri thức vật lý thì cần phải trình bày thật rõ và kỹ).
- Phải trình bày rõ ràng: mục đích, input, output và các cách thực hiện bài toán.
- Tránh đi sâu vào các công thức toán học phức tạp, chỉ cần tập trung trình bày ý nghĩa và vai trò của các công thức đó trong đề tài.

## 3. Về Hình thức Slide
- Hình ảnh, biểu đồ đưa vào phải có **mục đích rõ ràng**, đóng vai trò minh họa cụ thể cho cách giải quyết của mình trong bài.
  - *Ví dụ:* Khi nói về việc dùng hệ thức Knudsen để điền khuyết dữ liệu độ mặn thông qua dữ liệu Clorua, cần phải có biểu đồ/hình ảnh so sánh dữ liệu "trước" và "sau" khi thực hiện phương pháp này để người xem hình dung trực quan hơn.

---

## 4. Gợi ý cấu trúc trình tự Slide (Khoảng 18 Slide)

**Slide 1: Trang bìa (Báo cáo)**
- Tên đề tài
- Sinh viên thực hiện, Giảng viên hướng dẫn
- Logo khoa hoặc trường
- Footer (chân slide): Ghi ngày tháng, địa điểm thực hiện

**Slide 2: Tổng quan (Agenda - có thể 1 đến 2 slide)**
1. Giới thiệu
2. Mục tiêu
3. Quy trình thực hiện bài toán
4. Kết quả đạt được
5. Kết luận và Hướng phát triển

**Slide 3: Giới thiệu (Đặt vấn đề & Mục tiêu)**
- **Đặt vấn đề:** Xâm nhập mặn khu vực ĐBSCL, mức độ nghiêm trọng của vấn đề, thiệt hại gây ra.
- **Mục tiêu:** Xây dựng một hệ thống Trí tuệ nhân tạo có khả năng Cảnh báo sớm nguy cơ và Dự báo giá trị thực tế cho các điểm quan trắc rải rác.

**Slide 4: Giới thiệu (Thông tin bài toán)**
- Qua khảo sát và nghiên cứu, nhận thấy bài toán cần có các thông tin về:
  - **Không gian:** Tọa độ địa lý (longitude, latitude, z.elev).
  - **Thời gian:** Thời điểm quan trắc (Thể hiện qua ngày, tháng, năm).
  - **Khí tượng - Thủy văn:** Mực nước thượng nguồn.
  - **Chất lượng nước:** Độ mặn, nồng độ Clorua.
- Nêu rõ **Input** của mô hình là gì, **Output** là gì. 
  - *Lưu ý quan trọng:* Mục đích chính của đề tài là CẢNH BÁO (tức phân loại), việc dự báo nồng độ chỉ là phụ. Phần mục tiêu, input, output phải thể hiện rõ tinh thần này.

**Slide 5: Khó khăn, thách thức**
- Các trạm lấy mẫu rải rác, không liên tục theo thời gian (các trạm đo một thời gian rồi ngưng).
- Dữ liệu cảm biến nhiễu, thủng lỗ do gián đoạn đo đạc.
- Trạm đo không có lịch sử dài hạn, không thể sử dụng phương pháp chuỗi thời gian (Time-series) thuần túy.

**Slide 6: Quy trình thực hiện bài toán**
- Thu thập dữ liệu.
- Tiền xử lý dữ liệu (làm sạch dữ liệu, xử lý dữ liệu thiếu, đồng bộ dữ liệu quan trắc nhiều nguồn).
- Tích hợp tri thức vật lý (kết hợp các quy luật thủy văn để tăng độ tin cậy dự báo).
- Xây dựng mô hình (chọn mô hình, huấn luyện mô hình).
- Đánh giá, kiểm định mô hình.

**Slide 7: Thu thập dữ liệu**
- Nói qua phương pháp thu thập (ví dụ: dùng thư viện Pandas hay thư viện Request để crawl, ...).
- **Nguồn dữ liệu:**
  - Dữ liệu mực nước: Thu thập từ Ủy hội sông Mekong (https://monitoring.mrcmekong.org/).
  - Dữ liệu chất lượng nước, không gian: Thu thập từ Trung tâm dữ liệu vùng ĐBSCL - MKDC (https://mkdc.com.vn/).

**Slide 8: Tiền xử lý dữ liệu**
- Làm đúng theo các bước (Trình bày rõ: Dùng phương pháp nào? Để xử lý dữ liệu gì? Kết quả ra sao?).
- Nội suy tuyến tính.
- Sử dụng hệ thức Knudsen phục hồi dữ liệu từ Clorua.
- Thuật toán Stochastic PMM-KNN.

**Slide 9: Tích hợp tri thức vật lý (Feature Engineering)**
- **Không gian, địa hình:** Tọa độ, độ cao (Z.Elev), Khoảng cách từ trạm Tân Châu đến điểm đo độ mặn,khoảng cách tới biển gần nhất(mô tả ảnh hưởng của vị trí và địa hình tới độ mặn).
- **Chu kỳ tuần hoàn** (Thời gian).
- **Đặc trưng trễ của mực nước** (Lag features).
- **Đặc trưng trễ dị thường của mực nước** (Anomaly features).

**Slide 10: Công thức của tích hợp tri thức vật lý**
- Đưa công thức tính toán ra (Ví dụ: công thức tính khoảng cách tới biển).
- Nêu các trường thông tin tương ứng:
  - Khoảng cách tới biển dựa trên tọa độ địa lý (Tên trường).
  - Chu kỳ tuần hoàn (Tên trường).
  - Đặc trưng trễ của mực nước (Tên trường).
  - Đặc trưng trễ dị thường của mực nước (Tên trường).

**Slide 11: Phân tích các đặc trưng**
- Dùng biểu đồ/chỉ số tương quan để chứng minh được rằng việc tích hợp các tri thức vật lý là hợp lý và mang lại giá trị lớn cho mô hình.

**Slide 12: Xây dựng mô hình (Chọn & Huấn luyện mô hình)**
- *Lưu ý lại:* Mục tiêu chính là cảnh báo (phân loại), dự báo là phụ. Phải thể hiện rõ điều này.
- Vì mục tiêu chính là cảnh báo nên cần xây dựng mô hình phân loại nhị phân (Phân loại: Mặn / Không mặn).
- Dựa vào kết quả của mô hình phân loại, tiếp tục xây dựng mô hình dự báo (hồi quy) nồng độ mặn thực tế cho các điểm quan trắc.

**Slide 13: Kiến trúc / Input - Output cụ thể của từng phần**
- **Phần 1: Mô hình phân loại (Cảnh báo Mặn/Không mặn)**
  - Input: Các đặc trưng đã xử lý và tích hợp.
  - Output: Xác suất mặn/không mặn, phân định ngưỡng mặn.
- **Phần 2: Mô hình hồi quy (Dự báo nồng độ mặn)**
  - Input: Các đặc trưng đã xử lý và tích hợp (bao gồm kết quả lọc từ mô hình phân loại).
  - Output: Nồng độ mặn thực tế (‰).

**Slide 14: Thông số kỹ thuật mô hình**
- Các mô hình được sử dụng (ví dụ: XGBoost Classifier / Regressor).
- Các thông số, siêu tham số (Hyperparameters) thiết lập cho model.

**Slide 15: Kết quả, Đánh giá, Kiểm định mô hình**
- Các chỉ số đánh giá (Accuracy, MCC, R2, MAE...).

**Slide 16: Biểu đồ trực quan kết quả**
- Biểu đồ so sánh nồng độ mặn đo được thực tế và nồng độ mặn dự báo (Plotting).

**Slide 17: Đánh giá so sánh**
- So sánh các mô hình với nhau (nếu có).
- Ưu/Nhược điểm của từng mô hình.
- Chỉ ra và kết luận mô hình nào là tốt nhất, phù hợp nhất cho bài toán này.

**Slide 18: Kết luận và Hướng phát triển**
- Nhấn mạnh lại tính khả thi của hệ thống cảnh báo.
- Nêu những hướng cải thiện trong tương lai.




