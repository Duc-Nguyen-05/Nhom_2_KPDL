# KỊCH BẢN THUYẾT TRÌNH CHUYÊN SÂU: THU THẬP & TIỀN XỬ LÝ DỮ LIỆU ĐẾN PHÂN TÍCH ĐẶC TRƯNG
*(Speaker: Lê Đức Nguyên | Thời lượng tối ưu cho phần này: ~3.5 phút)*

---

### **SLIDE 8: THU THẬP DỮ LIỆU - NGUỒN DỮ LIỆU**

*   **Nội dung chính hiển thị trên Slide:**
    *   Logo MRC (Mekong River Commission) & Link: https://monitoring.mrcmekong.org/
    *   Logo MKDC (Mekong Delta Center) & Link: https://mkdc.com.vn/
    *   Các danh mục dữ liệu bóc tách: Mực nước (thủy văn), chất lượng nước (độ mặn, Clorua), dữ liệu không gian (tọa độ các trạm).
*   **Chỉ dẫn phi ngôn ngữ & Tông giọng:**
    *   *Hành động:* Nguyên bước lên tự tin, đứng thẳng hướng về hội đồng. Tay cầm bút trình chiếu (laser pointer), chỉ vào logo của hai cơ quan đầu mối (MRC và MKDC).
    *   *Tông giọng:* Trang trọng, rõ ràng, nhấn mạnh vào tính **chính thống** và **tin cậy** của nguồn dữ liệu.
*   **Lời thoại chi tiết (Script):**
    > "Kính thưa hội đồng, bước vào giai đoạn hiện thực hóa đề tài, thách thức đầu tiên nhóm phải giải quyết là xây dựng một nền tảng dữ liệu thực địa. 
    > 
    > Vì vậy, chúng em đã tiến hành thu thập dữ liệu từ hai nguồn chính thống và uy tín nhất hiện nay: Thứ nhất là **Dữ liệu thủy văn mực nước** từ Ủy hội sông Mekong quốc tế (MRC) . Thứ hai là **Dữ liệu chất lượng nước và không gian địa lý** từ Trung tâm dữ liệu vùng ĐBSCL (MKDC)."
---

### **SLIDE 9: THU THẬP DỮ LIỆU - KẾT QUẢ THU THẬP**

*   **Nội dung chính hiển thị trên Slide:**
    *   Bảng tóm tắt kết quả: 6 trạm mực nước đầu nguồn và liên vùng (Tân Châu, Châu Đốc, Cần Thơ, Mỹ Thuận, Vĩnh Long, Gành Hào).
    *   Mạng lưới đo mặn: Hơn 300 trạm đo mặn rải khắp các tỉnh ven biển ĐBSCL.
    *   Quy mô & Miền thời gian: **2196 bản ghi cực kỳ rời rạc** trong 6 năm, tập trung vào **Tháng 3 - Tháng 6** hàng năm (cao điểm mùa khô).
*   **Chỉ dẫn phi ngôn ngữ & Tông giọng:**
    *   *Hành động:* Chỉ laser pointer vào mạng lưới hơn 300 trạm đo mặn trên bản đồ. Giọng điệu hào sảng, nhấn mạnh vào bài toán thực tiễn.
    *   *Tông giọng:* Chậm rãi, tự tin, nhấn mạnh tính **rời rạc** và **thách thức thực tế** của dữ liệu.
*   **Lời thoại chi tiết (Script):**
    > Kết quả thu thập dữ liệu của chúng em ghi nhận dữ liệu mực nước ở Tân Châu từ 2016 - hiện tại, 15 phút/lần và dữ liệu chất lượng nước, không gian địa lý ở hơn 300 trạm đo. Tuy nhiên, quy mô dữ liệu thực tế thu thập được chỉ dừng ở mức **2196 bản ghi từ tháng 3 - tháng 6 trong vòng 6 năm(2016 - 2022).
    > 
    > Về mặt khoa học dữ liệu, đây là một tập dữ liệu **vô cùng rời rạc và đứt gãy nghiêm trọng**.
    > 
    > Tuy nhiên, thay vì xem đây là một hạn chế, nhóm chúng em đã xem đây là một cơ hội thực tiễn để kiểm chứng năng lực thực tế của AI. 

---

### **SLIDE 10: TIỀN XỬ LÝ DỮ LIỆU - LÀM SẠCH DỮ LIỆU**

*   **Nội dung chính hiển thị trên Slide:**
    *   **Làm sạch:** Bộ lọc logic loại bỏ độ mặn âm, lỗi cảm biến.
    *   **Nội suy chéo vật lý:** Công thức Knudsen: $S = 1.80665 \times Cl$.
    *   **Stochastic PMM-KNN:** Đồ thị so sánh phân phối mực nước Tân Châu trước và sau điền khuyết.
*   **Chỉ dẫn phi ngôn ngữ & Tông giọng:**
    *   *Hành động:* Nhấn mạnh bằng laser pointer vào công thức Knudsen và đồ thị phân phối.
    *   *Tông giọng:* Thuyết phục, tự hào vì đây là **điểm sáng học thuật (Physics-Informed AI)**.
*   **Lời thoại chi tiết (Script):**

"Dữ liệu thô luôn đi kèm sai số. Vì vậy nhóm chúng em đã thực hiện tiền xử lý các trường hợp mâu thuẫn vật lý như: có độ mặn nhưng nồng độ Clorua bằng 0 và ngược lại. Chúng em chuyển các giá trị không hợp lệ này thành giá trị khuyết để chuẩn bị cho bước tiếp theo: điền khuyết dữ liệu."

### **SLIDE 11: TIỀN XỬ LÝ DỮ LIỆU - ĐIỀN KHUYẾT DỮ LIỆU (TÍCH HỢP VẬT LÝ KNUDSEN)**

    *   **Nội suy chéo vật lý:** Công thức Knudsen: $S = 1.80665 \times Cl$ (độ mặn tính từ nồng độ Clorua).
    *   Nội suy tuyến tính (Linear Interpolation) cho khoảng khuyết ngắn dưới 3 ngày.
    *   Forward Fill (Ffill) và Backward Fill (Bfill) cho các giá trị biên.
*   **Chỉ dẫn phi ngôn ngữ & Tông giọng:**
    *   *Hành động:* Nhấn mạnh bằng laser pointer vào công thức Knudsen. Nói chậm lại, giọng điệu tự hào vì đây là **điểm sáng học thuật**.
    *   *Tông giọng:* Đầy sức thuyết phục, tự tin cao độ, nhấn mạnh yếu tố **"Tích hợp tri thức vật lý"**
*   **Lời thoại chi tiết (Script):**
"Đây là một trong những điểm nổi bật của đề tài. Thay vì sử dụng các phương pháp điền khuyết truyền thống như tính trung bình hay trung vị, nhóm chúng em đã lồng ghép tri thức vật lý. Đối với độ mặn, chúng em sử dụng hệ thức knudsen trong hải dương học để khôi phụ gia trị mặn khi biết nồng độ Clorua. Sử dụng nội suy tuyến tính trong phạm vi 3 ngày khi dữ liệu khuyết độ mặn và Clorua. Nếu dữ liệu bị thiếu ở 2 biên tập dữ liệu thì chúng em sử dụng phương pháp điền tiến và điền lùi."

### **SLIDE 12: TIỀN XỬ LÝ DỮ LIỆU - ĐIỀN KHUYẾT MỰC NƯỚC BẰNG STOCHASTIC PMM-KNN**
*   **Lời thoại chi tiết (Script):**
"Đối với mực nước Tân Châu ở thượng nguồn chúng em sử dụng thuật toán **PMM-KNN**. Nhìn vào biểu đồ trên slide, phần màu đỏ là phân phối của dữ liệu sau khi điền khuyết, bám khít với đường màu xanh là phân phối của dữ liệu gốc. Điều này chứng minh phương pháp này đã **bảo toàn trọn vẹn phương sai và cấu trúc phân phối tự nhiên của dòng chảy**"

---

### **SLIDE 13: TIỀN XỬ LÝ DỮ LIỆU - KỸ THUẬT ĐẶC TRƯNG (FEATURE ENGINEERING)**

*   **Nội dung chính hiển thị trên Slide:**
    *   **Biến độ trễ (Lags):** Mực nước Tân Châu trễ 1-7 ngày.
    *   **Biến chu kỳ (Cyclical):** Biến đổi Month/DayOfYear qua hàm $Sin/Cos$.
*   **Lời thoại chi tiết (Script):**
    "AI sẽ không thể hiểu được quy luật vật lý, thủy văn nếu chúng ta không dạy chúng. Do đó, ở bước kỹ thuật đặc trưng, chúng em sẽ chủ động dạy cho AI các định luật thủy văn qua các đặc trưng như:
    - Đặc trưng về độ trễ: Tạo trễ mực nước trạm Tân Châu 1-7 ngày để mô hình học được thời gian nước chảy từ thượng nguồn xuống.
    - Đặc trưng về thời gian: ngày tháng tuyến tính sẽ được nén thành dạng hình sin/cos để giữ được tính chu kì"

### **SLIDE 14: TIỀN XỬ LÝ DỮ LIỆU - KỸ THUẬT ĐẶC TRƯNG (FEATURE ENGINEERING)**
*   **Nội dung chính hiển thị trên Slide:**
    *   **Đặc trưng khoảng cách:** Tính toán khoảng cách Haversine từ các trạm quan trắc đến tuyến sông chính, nhân với Hệ số uốn khúc sông thực nghiệm 1.3 để mô phỏng đường đi thực tế của dòng chảy.
*   **Lời thoại chi tiết (Script):**
    "Đặc trưng không gian gồm các thông số như Tọa độ Kinh/Vĩ độ, khoảng cách từ các trạm đo mặn đến cửa biển gần nhất, khoảng cách đến trạm mực nước Tân Châu được tính bằng công thức Haversine. Trên biểu đồ là phân bố các trạm, trong đó các mốc màu đỏ là các cửa biển mà chúng em đặt ra để tính khoảng cách ra biển gần nhất."  

### **SLIDE 15: TIỀN XỬ LÝ DỮ LIỆU - KỸ THUẬT ĐẶC TRƯNG (FEATURE ENGINEERING)**
*   **Nội dung chính hiển thị trên Slide:**
    *   **Chỉ số thống kê mực nước Tân Châu** : Giá trị trung bình, độ lệch chuẩn và giá trị lớn nhất trong 7 ngày gần nhất.
    *   **Độ bất thường** : Được tính bằng giá trị mực nước hiện tại trừ đi giá trị trung bình mực nước tương ứng, giúp mô hình tập trung vào sự sai lệch so với điều kiện bình thường.
    *   **Tương tác động lực học** : Được tính bằng cách dùng Mực nước Tân Châu bất thường trễ 5 ngày chia cho Khoảng cách đến Cửa biển gần nhất.
*   **Lời thoại chi tiết (Script):**
    "Ngoài ra, nhóm chúng em còn tạo thêm các đặc trưng về chỉ số thống kê mực nước Tân Châu trong 7 ngày gần nhất để mô hình có thể hiểu được các biến động của dòng chảy. Đặc trưng về độ bất thường giúp mô hình tập trung vào các tín hiệu cảnh báo cực đoan do tác động của đợt hạn mặn nghiêm trọng. Cuối cùng là đặc trưng tương tác động lực học, phản ánh sức giằng co giữa triều biển và dòng chảy." 
### **SLIDE 16: TIỀN XỬ LÝ DỮ LIỆU - Kết quả (FEATURE ENGINEERING)**
**Nội dung chính hiển thị trên Slide:**
    *   **Biến mục tiêu** : Salinity (Độ mặn)
    *   **Nhóm biến không gian**
    *   **Nhóm biến thời gian**
    *   **Nhóm biến Tân Châu**
  **Lời thoại chi tiết (Script):**
    "Sau khi điền khuyết và khai phá ra các đặc trưng, chúng ta có một không gian gồm **31 đặc trưng** được chia thành 3 nhóm chính: Nhóm biến không gian, nhóm biến thời gian, nhóm biết Tân Châu. Ngoài ra biến mục tiêu của chúng ta là Salinity (Độ mặn).
    "
### **SLIDE 17: PHÂN TÍCH ĐẶC TRƯNG (FEATURE SELECTION)**

*   **Nội dung chính hiển thị trên Slide:**
    *   Biểu đồ cột mức độ quan trọng (XGBoost Feature Importance).
    *   Từ **31 đặc trưng** lọc xuống còn **24 đặc trưng tinh túy nhất** (chiếm 95% Gain).
    *   Các đặc trưng đứng đầu: `latitude`, `TanChau_lag1_Anomaly`, `longitude`, `TanChau_WL_lag7`...
*   **Chỉ dẫn phi ngôn ngữ & Tông giọng:**
    *   *Hành động:* Chỉ vào cột cao nhất (Latitude) và cột Anomaly.
    *   *Tông giọng:* Dứt khoát, chốt hạ đầy thuyết phục.
*   **Lời thoại chi tiết (Script):**
    > "Tuy nhiên nếu đưa cả 31 đặc trưng vào mô hình để dự đoán độ mặn thì có thể dẫn đến nhiễu thông tin, làm giảm độ chính xác của mô hình. Vì vậy, nhóm em sẽ đánh giá mức độ đóng góp dựa trên chỉ số **Gain** của mô hình XGBoost. Chúng em quyết định giữ lại **24 đặc trưng tinh túy nhất**, chiếm 95% tổng lượng thông tin. 
    > 
    > Nhìn vào biểu đồ trên màn hình, kết quả vô cùng logic với địa lý:
    > *   Biến **Vĩ độ (Latitude)** quan trọng nhất, phản ánh khoảng cách từ nội đồng ra biển.
    > *   Đứng thứ hai là **Độ bất thường mực nước Tân Châu (Anomaly)**, khẳng định dòng chảy thượng nguồn chính là chìa khóa đẩy lùi các đợt mặn cực đoan.
    > 
    > Sự kết hợp của 24 đặc trưng tinh túy này tạo nên một màng lọc dữ liệu hoàn hảo, giúp AI tự nhận diện ranh giới vật lý mặn - ngọt theo cả không gian lẫn thời gian. Kính thưa hội đồng, bộ dữ liệu sạch và giàu tri thức này sẽ được đưa vào các mô hình như thế nào? Em xin nhường lời cho bạn Minh trình bày phần kiến trúc của mô hình."

---
**[KẾT THÚC PHẦN TRÌNH BÀY CỦA NGUYÊN]**
*(Nguyên mỉm cười gật đầu chào hội đồng, lùi lại nhường mic cho Minh)*
