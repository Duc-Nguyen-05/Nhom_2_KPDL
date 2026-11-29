# KỊCH BẢN THUYẾT TRÌNH BẢO VỆ ĐỀ TÀI (10 PHÚT)

**Lưu ý chung cho 2 speaker (Minh & Nguyên):** 
- *Không bao giờ đọc chữ trên slide.* Slide chỉ là từ khóa, kịch bản này là những gì các bạn **thực sự nói** để thuyết phục hội đồng. 
- *Giọng điệu:* Tự tin, nhấn mạnh vào những cụm từ in đậm (đây là các thuật ngữ chuyên môn "ăn tiền" đã được chắt lọc từ báo cáo).
- *Tương tác:* Khi nhắc đến biểu đồ, nhớ dùng tay hoặc bút laser chỉ thẳng vào vùng đang phân tích.

---

## PHẦN 1: ĐẶT VẤN ĐỀ VÀ BỐI CẢNH 
**(Speaker: Minh | Thời gian: ~2.5 phút)**

**(Slide 1: Tiêu đề)**
**Minh:** Kính thưa Hội đồng đánh giá, thưa các thầy cô và quý vị đại biểu. Em là Phạm Ngọc Minh, cùng với bạn Lê Đức Nguyên, hôm nay chúng em rất vinh dự được trình bày kết quả nghiên cứu của đề tài: *"Xây dựng hệ thống Trí tuệ nhân tạo nhằm dự báo, cảnh báo nguy cơ xâm nhập mặn tại vùng Đồng bằng sông Cửu Long"*. Đề tài được thực hiện dưới sự hướng dẫn tâm huyết của TS. Tạ Quang Chiểu.

**(Slide 2: Tổng quan)**
**Minh:** Bài trình bày của chúng em sẽ đi qua 5 nội dung chính: Từ việc nhận diện bài toán, quy trình xử lý dữ liệu phức tạp, kiến trúc mô hình, cho đến phân tích chuyên sâu các kết quả đạt được.

**(Slide 3: Bối cảnh & Mục tiêu)**
**Minh:** Thưa hội đồng, xâm nhập mặn tại ĐBSCL không còn là câu chuyện của tự nhiên, mà đã trở thành một thiên tai có tính dị thường cực kỳ cao. Mục tiêu cốt lõi của chúng em không chỉ là làm ra một mô hình chạy được, mà phải là một hệ thống **cảnh báo sớm có độ tin cậy thực tiễn cao** – giúp các cơ quan quản lý ra quyết định đóng/mở cống chính xác.

**(Slide 4: Thông tin bài toán)**
**Minh:** Để làm được điều đó, hệ thống cần giải quyết bài toán đa chiều: kết hợp tọa độ không gian rải rác, chuỗi thời gian đứt đoạn và đặc biệt là động lực học phức tạp giữa lực cản nước ngọt thượng nguồn và áp lực triều vùng cửa sông.

**(Slide 5: Khó khăn)**
**Minh:** Khó khăn lớn nhất mà chúng em phải đối mặt không nằm ở thuật toán, mà nằm ở **bản chất dữ liệu thực địa**. Dữ liệu tại Việt Nam thường xuyên đứt gãy, các trạm đo rải rác. Quan trọng nhất, dữ liệu mặn mang tính **"bùng nổ điểm không" (Zero-inflated)** – tức là phần lớn thời gian trong năm sông ngòi là nước ngọt (độ mặn = 0), các đỉnh mặn cực đoan xuất hiện rất thưa thớt nhưng lại mang tính tàn phá. Nếu đưa thẳng vào các mô hình Machine Learning truyền thống, mô hình sẽ bị thiên lệch hoàn toàn.

**(Slide 6: Quy trình thực hiện)**
**Minh:** Để hóa giải thách thức này, chúng em thiết kế một quy trình 5 bước nghiêm ngặt, trải dài từ làm sạch dữ liệu, số hóa tri thức vật lý vào hệ thống, cho đến xây dựng kiến trúc máy học lai. 
Và để hội đồng hiểu rõ hơn cách chúng em "thuần hóa" tập dữ liệu nhiễu này, em xin nhường lời cho bạn Nguyên trình bày về khâu Xử lý và Khai phá dữ liệu.

*(Minh gật đầu, lùi lại nhường vị trí trung tâm. Nguyên bước lên.)*

---

## PHẦN 2: XỬ LÝ DỮ LIỆU & SỐ HÓA TRI THỨC VẬT LÝ 
**(Speaker: Nguyên | Thời gian: ~4 phút)**

**Nguyên:** Dạ vâng, xin cảm ơn Minh. Kính thưa hội đồng, em là Lê Đức Nguyên. 

**(Slide 7 & 8: Thu thập dữ liệu)**
**Nguyên:** Để có đủ cơ sở xây dựng mô hình, nhóm đã tự động hóa việc thu thập dữ liệu từ Ủy hội sông Mekong (MRC) và Trung tâm dữ liệu ĐBSCL. Chúng em không tải file thủ công mà phân tích trực tiếp luồng Network, bóc tách các gói tin JSON qua Fetch/XHR để đảm bảo luồng dữ liệu liên tục.

**(Slide 9: Kết quả thu thập)**
**Nguyên:** Dữ liệu thu về bao trùm mạng lưới hơn 300 trạm đo mặn và 6 trạm mực nước đầu nguồn trong 6 năm. Tuy nhiên, quy mô thực tế cực kỳ rời rạc với chỉ **2196 bản ghi**, tập trung hoàn toàn vào mùa hạn từ **Tháng 3 đến Tháng 6** hàng năm. Sự thưa thớt cực đoan này chính là cơ sở khoa học để chúng em loại bỏ hoàn toàn các mô hình chuỗi thời gian đơn trạm (như LSTM, ARIMA) và xây dựng một **Mô hình máy học toàn vùng (Global Spatial-Temporal)** để tối ưu hóa khả năng chia sẻ tri thức không gian.

**(Slide 10 & 11: Làm sạch & Khôi phục dữ liệu vật lý)**
**Nguyên:** Khi gặp dữ liệu khuyết, chúng em KHÔNG dùng nội suy toán học mù quáng. Đặc biệt, để tránh làm méo mó phân phối trên tập dữ liệu thưa 2196 bản ghi, nhóm tuyệt đối không nội suy mù quáng cho biến mục tiêu độ mặn. Chúng em chỉ áp dụng **Nội suy chéo vật lý** qua **hệ thức Knudsen** ($S = 1.80665 \times Cl$) khi có đo đạc Clorua song song để khôi phục độ mặn chính xác 100% về mặt lý hóa.

**(Slide 12: Điền khuyết Stochastic PMM-KNN)**
**Nguyên:** Đối với chuỗi mực nước bị đứt gãy dài ngày, chúng em dùng thuật toán ngẫu nhiên Stochastic PMM-KNN. Hội đồng có thể thấy trên biểu đồ phân phối, vùng màu đỏ sau khi điền khuyết bám khớp hoàn hảo với dữ liệu gốc màu xanh. Nó bảo toàn được sự biến động tự nhiên thay vì làm phẳng dữ liệu thành các đường thẳng vô lý.

**(Slide 13, 14, 15: Feature Engineering - ĐIỂM SÁNG CỦA ĐỀ TÀI)**
**Nguyên:** Kính thưa hội đồng, AI không thể tự hiểu thủy văn nếu ta không dạy nó. Tại bước Kỹ thuật đặc trưng, chúng em đã **số hóa tri thức vật lý** thành các biến toán học:
1. Đầu tiên là **Biến chu kỳ**: Chúng em nén thời gian thành hàm lượng giác Sin/Cos để AI hiểu được quy luật mùa vụ lặp lại.
2. Thứ hai là **Khoảng cách uốn khúc**: Không dùng đường chim bay, chúng em dùng hàm Haversine nhân với hệ số uốn khúc của sông để tính chính xác quãng đường dòng chảy.
3. Cuối cùng, và quan trọng nhất, là **Biến dị thường (Anomaly)** và **Độ trễ (Lags)**. Chúng em trích xuất mực nước Tân Châu lùi về từ 1 đến 7 ngày trước, kết hợp trừ đi giá trị nền để lọc ra các "cú sốc xả đập" hoặc "hạn hán cực đoan".

**(Slide 16: Phân tích đặc trưng)**
**Nguyên:** Kết quả, qua hệ thống đối soát chép giữa tương quan Spearman và XGBoost Feature Importance, chúng em đã chắt lọc, giữ lại 24 đặc trưng tinh túy nhất. Bộ tính năng này giúp mô hình không cần phải chia nhỏ cho từng vùng, mà có khả năng **tự nhận diện ranh giới mặn - ngọt theo không gian.**
Vậy 24 đặc trưng này sẽ được đưa vào cỗ máy dự báo như thế nào? Em xin nhường lời lại cho bạn Minh để trình bày về Kiến trúc Lõi.

*(Nguyên mỉm cười gật đầu, Minh bước lên nhận lại mic.)*

---

## PHẦN 3: KIẾN TRÚC HYBRID VÀ PHÂN TÍCH KẾT QUẢ
**(Speaker: Minh | Thời gian: ~3.5 phút)**

**Minh:** Xin cảm ơn Nguyên. Thưa hội đồng, có dữ liệu sạch là chưa đủ. Như em đã trình bày ở Slide 5, dữ liệu của chúng ta ngập tràn các giá trị 0 của vùng nước ngọt. Nếu dùng thẳng mô hình hồi quy, thuật toán sẽ bị kéo tụt xuống và không thể bắt được đỉnh mặn.

**(Slide 17: Kiến trúc Hybrid XGBoost)**
**Minh:** Giải pháp đột phá của chúng em là đập bỏ tư duy hồi quy đơn lẻ, thiết lập một **Kiến trúc máy học lai (Hybrid) phân tách rủi ro** gồm 2 bài toán nối tiếp:
- **Bài toán 1 (Gác cổng - Phân loại):** Nhiệm vụ duy nhất của nó là quét xem vùng nước đó có bị mặn hay không. 
- **Bài toán 2 (Dự báo - Hồi quy):** Chỉ khi Bài toán 1 mở cổng (xác suất rủi ro > ngưỡng), dữ liệu mới được đưa vào đây. Tại đây, chúng em áp dụng kỹ thuật **Phạt trọng số (Sample Weights)** – đỉnh mặn càng cao, mô hình bị phạt càng nặng nếu đoán sai, ép nó phải bám sát cực đoan.

**(Slide 18, 19, 20, 21: Tham số mô hình)**
**Minh:** *(Chỉ lướt qua, không đọc số)* Để tìm ra "người gác cổng" xuất sắc nhất, chúng em đã thử nghiệm 3 biến thể: XGBoost, CatBoost, và Logistic Regression (như một Baseline tuyến tính). Các siêu tham số được tối ưu hóa như trên màn hình.

**(Slide 22: Kết quả định lượng)**
**Minh:** Và đây là kết quả kiểm thử. Cấu hình **XGBoost + XGBoost** chiến thắng tuyệt đối.
Tại sao chúng em lại nhấn mạnh vào chỉ số MCC (0.8196)? Vì trong dữ liệu mất cân bằng, Accuracy (độ chính xác) rất hay nói dối. MCC cao chứng tỏ màng lọc XGBoost hầu như không để lọt bất kỳ cảnh báo giả nào. Nó mở đường cho hệ số $R^2$ của bài toán hồi quy đạt mức 0.7185 – một con số rất ấn tượng với dữ liệu thực địa đa trạm.

**(Slide 23 & 24: Phân tích trực quan - ĐỈNH ĐIỂM THUYẾT PHỤC)**
**Minh:** Xin mời hội đồng nhìn vào biểu đồ thực tế này. 
Ở kiến trúc Logistic và CatBoost, rào chắn logic bị xuyên thủng! Hội đồng có thể thấy nửa dưới biểu đồ (vùng nước ngọt) ngập tràn các "đỉnh sóng ảo". Dù thực tế là nước ngọt, mô hình vẫn báo mặn từ 10-15‰. Điều này cực kỳ nguy hiểm vì nó sẽ kích hoạt lệnh đóng cống sai lệch, giết chết giao thông thủy và sinh thái.
Ngược lại, ở biểu đồ của **XGBoost + XGBoost**, sự tĩnh lặng ở vùng nước ngọt là tuyệt đối. Đường dự báo bám chặt y=0. Và khi có mặn cực đoan xuất hiện ở mức 38‰, thuật toán lập tức vùng lên bám chóp cực kỳ sắc nét.

**(Slide 25: Kết luận & Hạn chế)**
**Minh:** Tóm lại, kiến trúc Hybrid kết hợp XGBoost là giải pháp vững chắc nhất.
Tuy nhiên, chúng em cũng thẳng thắn nhìn nhận hạn chế. Hệ thống hiện tại rất nhạy bén với tự nhiên, nhưng lại chưa có dữ liệu đầu vào về **vận hành đóng/mở cống đập nhân tạo** của địa phương. Do đó đôi khi tự nhiên báo mặn, nhưng người ta đã đóng cống thì thực tế lại đo được ngọt. 
Đây chính là tiền đề để nhóm phát triển hướng đi tương lai: Nâng cấp thành **Hệ thống cảnh báo thời gian thực (Real-time)** với cơ chế đồng hóa dữ liệu (Data Assimilation).

**(Slide 26: Lời cảm ơn)**
**Minh:** Đề tài không chỉ dừng ở góc độ học thuật mà hoàn toàn có tiềm năng đóng gói thành nền tảng hỗ trợ ra quyết định cho ĐBSCL.
Dạ vâng, trên đây là toàn bộ phần trình bày của nhóm. Chúng em xin chân thành cảm ơn sự lắng nghe của Hội đồng và rất mong nhận được những nhận xét quý báu từ các thầy cô ạ!

--- 
**[KẾT THÚC KỊCH BẢN]**
