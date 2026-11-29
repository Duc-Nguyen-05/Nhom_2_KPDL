# KỊCH BẢN THUYẾT TRÌNH BÁO CÁO TIẾN ĐỘ NGHIÊN CỨU
**Đề tài:** XÂY DỰNG CÁC MÔ HÌNH TRÍ TUỆ NHÂN TẠO NHẰM DỰ BÁO, CẢNH BÁO NGUY CƠ XÂM NHẬP MẶN KHU VỰC ĐỒNG BẰNG SÔNG CỬU LONG

*Tài liệu này được thiết kế theo chuẩn báo cáo khoa học (Academic Presentation), phân tách rõ ràng giữa phần "Chữ hiện trên Slide" (ngắn gọn, trực quan) và phần "Lời nói của báo cáo viên" (giải thích sâu, thể hiện tư duy nghiên cứu).*

---

## Slide 1: Tiêu đề & Đặt vấn đề
**[Nội dung hiện trên Slide]**
- **Tên đề tài:** Xây dựng mô hình AI dự báo, cảnh báo nguy cơ xâm nhập mặn khu vực ĐBSCL.
- **Bối cảnh:** Xâm nhập mặn tại ĐBSCL diễn biến dị thường, gây thiệt hại nghiêm trọng cho sản xuất nông nghiệp.
- **Mục tiêu cốt lõi:** Chuyển đổi từ "Đo đạc hiện trạng" sang "Hệ thống Cảnh báo sớm" và "Dự báo cường độ mặn" cho các tọa độ không gian bất kỳ.

**[Kịch bản thuyết trình (What to say)]**
> "Dạ em chào Thầy. Hôm nay em xin phép báo cáo tiến độ thực hiện đề tài 'Xây dựng mô hình AI dự báo và cảnh báo xâm nhập mặn tại ĐBSCL'. 
> Thưa Thầy, hiện tại ĐBSCL đang đối mặt với hạn mặn cực đoan. Các hệ thống phần mềm hiện tại đa phần chỉ dừng ở mức đo đạc trạm cố định hoặc nội suy hiện trạng. Mục tiêu của đề tài em hướng tới là xây dựng một hệ thống Trí tuệ nhân tạo có khả năng **Cảnh báo sớm** nguy cơ và **Dự báo giá trị thực tế** cho các điểm quan trắc rải rác, giúp bà con nông dân có thời gian đóng cống bảo vệ mùa màng."

---

## Slide 2: Nhận diện Bản chất Bài toán (Spatio-Temporal Challenge)
**[Nội dung hiện trên Slide]**
- **Đặc thù trạm đo:** Các trạm lấy mẫu rải rác, không liên tục theo thời gian (Mobile/Manual Stations).
- **Hệ quả:** Trạm đo không có lịch sử dài hạn, không thể sử dụng chuỗi thời gian tự hồi quy tại chỗ (No Local Autoregressive Lags).
- **Định nghĩa bài toán AI:** Hồi quy Không gian - Thời gian Tổng quát (Generalized Spatio-Temporal Regression). AI phải học quy luật vật lý chung để nội suy.

**[Kịch bản thuyết trình (What to say)]**
> "Khi tiếp cận dữ liệu, em nhận ra một thách thức rất lớn về Data Science: Dữ liệu của chúng ta thu thập từ các trạm rải rác và lấy mẫu theo từng đợt. Nghĩa là em không thể dùng phương pháp AI chuỗi thời gian thông thường (như lấy mặn hôm qua để đoán mặn hôm nay) vì trạm đó có thể không có dữ liệu của ngày hôm qua.
> Vì vậy, em đã cấu trúc lại bài toán: Đây là mô hình **Dự báo Không gian - Thời gian**. Em thiết kế để AI phải học và hiểu được quy luật vật lý chung của dòng sông: *Chỉ cần cho AI biết Tọa độ của trạm và Tình hình xả nước ở thượng nguồn, AI phải tự nội suy ra độ mặn tại đó.*"

---

## Slide 3: Tiền xử lý & Điền khuyết dữ liệu (Tri thức chuyên gia)
**[Nội dung hiện trên Slide]**
- **Thách thức:** Dữ liệu cảm biến nhiễu, thủng lỗ do gián đoạn đo đạc.
- **Giải pháp 1 (Nội suy Vật lý):** Sử dụng hệ thức Knudsen ($S = 1.80665 \times Cl^-$) để phục hồi độ mặn từ nồng độ Ion Clorua.
- **Giải pháp 2 (Nội suy Thống kê):** Thuật toán PMM-KNN tìm kiếm các mẫu có điều kiện thủy văn tương đồng trong lịch sử để điền khuyết các đợt đứt tín hiệu.

**[Kịch bản thuyết trình (What to say)]**
> "Về khâu tiền xử lý, dữ liệu thực tế bị khuyết thiếu khá nhiều. Thay vì điền số Trung bình cộng một cách máy móc, em đã áp dụng tri thức chuyên gia. 
> Đầu tiên, em dùng **Hệ thức Knudsen** trong hải dương học để phục hồi độ mặn dựa trên nồng độ Clorua nếu cảm biến mặn bị hỏng. Với các đoạn đứt gãy tín hiệu, em sử dụng thuật toán **Stochastic PMM-KNN**. Thuật toán này không vẽ ra một đường thẳng vô lý, mà nó tìm trong lịch sử những ngày có cùng điều kiện thời tiết để đắp vào, giúp bảo toàn được phương sai và tính dao động tự nhiên của dòng triều."

---

## Slide 4: Feature Engineering - Đưa Vật lý vào AI (Physics-Guided AI)
**[Nội dung hiện trên Slide]**
- **Không gian & Địa hình:** Tọa độ (`longitude`, `latitude`), Cao độ (`Z.Elev`) và `Dist_to_Sea` (Biểu diễn lực đẩy triều mặn).
- **Tuần hoàn chu kỳ (Cyclic Features):** Mã hóa Sin/Cos cho Ngày (`DayOfYear`) và Tháng (`Month`) để bắt tính mùa vụ.
- **Mạng lưới Đặc trưng Trễ Dị thường (Anomaly Lags):** 
  - Độ lệch mực nước trễ 1, 3, 5, 7 ngày từ 9 trạm thượng nguồn & giữa lưu vực (Tân Châu, Châu Đốc, Cần Thơ, Mỹ Thuận, Vị Thanh...).
  - `TSS_Anomaly`: Chỉ báo giao tranh mặn-ngọt dựa trên tổng chất rắn lơ lửng.

**[Kịch bản thuyết trình (What to say)]**
> "Đây là phần em tâm đắc nhất trong đề tài: Đưa quy luật Thủy văn vào Machine Learning. Thay vì chỉ dùng vài biến cơ bản, em đã xây dựng một bộ dữ liệu đồ sộ gồm gần 60 đặc trưng.
> Đầu tiên là 'Hệ tọa độ không gian' gồm Tọa độ, Cao độ Z.Elev và Khoảng cách ra biển để định lượng lực đẩy của triều mặn. Tiếp theo là các biến thời gian được mã hóa hàm Sin/Cos để AI hiểu được tính chu kỳ lặp lại của các mùa trong năm.
> Đặc biệt nhất là mạng lưới **Đặc trưng Trễ Dị thường (Anomaly Lags)**. Thay vì chỉ quan sát 1 trạm, em đã đưa vào độ lệch mực nước trễ 1, 3, 5, 7 ngày của một loạt 9 trạm huyết mạch từ thượng nguồn xuống hạ lưu như Tân Châu, Châu Đốc, Cần Thơ, Mỹ Thuận... Kết hợp với độ đục của nước (TSS Anomaly), AI có thể nhìn thấy bức tranh thủy văn toàn cảnh: Mạng lưới sông ngòi đang xả nước xuống với cường độ và độ đục như thế nào để đè bẹp triều mặn từ biển tiến vào."

---

## Slide 5: Kiến trúc Thuật toán - Mô hình Lai 2 Giai đoạn (Cascade Model)
**[Nội dung hiện trên Slide]**
- **Sự cố dữ liệu gốc:** Tình trạng "Bùng nổ điểm không" (Zero-inflated) do phần lớn thời gian trong năm là nước ngọt. Mô hình 1 lớp dễ bị chệch.
- **Giải pháp: Cascade XGBoost Architecture**
  - **Stage 1 (Classifier - Ưu tiên Cảnh báo):** Dự báo mức độ rủi ro (Có vượt ranh giới mặn hay không). Dùng `scale_pos_weight` chống lệch lớp.
  - **Stage 2 (Regressor - Dự báo Cường độ):** Chỉ kích hoạt khi Stage 1 báo nguy cơ. Dự báo chính xác giá trị ‰.

**[Kịch bản thuyết trình (What to say)]**
> "Thưa thầy, khi thiết kế mô hình AI, em gặp một rào cản lớn: Hầu hết thời gian ở ĐBSCL là nước ngọt (độ mặn bằng 0). Nếu dùng các mô hình dự báo hồi quy thông thường, AI sẽ sinh ra tính 'lười biếng', lúc nào cũng dự báo 0 để đạt tỷ lệ MAE thấp nhất.
> Để khắc phục hiện tượng bùng nổ điểm không này, em đã thiết kế **Kiến trúc Lai 2 Giai đoạn (Cascade XGBoost)**. 
> Giai đoạn 1 là Bộ Phân loại: Nó đóng vai trò như một hệ thống Cảnh báo sớm, chỉ quét xem ngày đó có nguy cơ nhiễm mặn hay không. Nếu Giai đoạn 1 bật còi báo động, Giai đoạn 2 là Bộ Hồi quy mới được kích hoạt để tính toán chính xác độ mặn là bao nhiêu phần ngàn. Việc chia để trị này giúp hệ thống vừa tập trung làm tốt khâu Cảnh báo sớm, vừa nhạy bén hơn hẳn với các đỉnh mặn cực đoan."

---

## Slide 6: Kết quả Sơ bộ & Định hướng Tối ưu (Next Steps)
**[Nội dung hiện trên Slide]**
- **Hiện trạng:** Đã hoàn thiện luồng Pipeline, cấu hình thành công kiến trúc Two-Stage XGBoost trên 2 Vùng sinh thái (Bán đảo Cà Mau & Sông Tiền/Hậu).
- **Vấn đề tồn đọng:** Nhánh Regressor đôi khi dự báo thấp đối với các cực trị mặn cao trong mùa khô do trạm đo di động thiếu trí nhớ dài hạn.
- **Kế hoạch Tối ưu (Roadmap):**
  1. **Data Cleaning:** Tách lọc đánh giá độc lập trên tập Dữ liệu Thực tế (Real Data), loại bỏ nhiễu từ dữ liệu điền khuyết.
  2. **Feature Interaction:** Bổ sung Đặc trưng Tương tác Vật lý (VD: `Dist_to_Sea / Upstream_Flow`).
  3. **Dynamic Threshold:** Áp dụng tối ưu ngưỡng F1-Score tự động cho nhánh Phân loại (Classifier).

**[Kịch bản thuyết trình (What to say)]**
> "Về mặt tiến độ, đến thời điểm hiện tại, em đã code xong toàn bộ luồng xử lý Data Pipeline và chạy thử nghiệm thành công mô hình XGBoost 2 giai đoạn trên hai cụm: Vùng Cà Mau và Vùng sông Tiền/Hậu.
> Tuy nhiên, vì trạm đo của chúng ta là trạm di động, AI đang thiếu thông tin về tình trạng mặn tích lũy tại chỗ, khiến nó gặp chút khó khăn trong việc nội suy các đỉnh mặn cực đoan (trên 30 phần ngàn) ở đỉnh điểm mùa khô. 
> Định hướng tuần tới của em để xử lý dứt điểm vấn đề này là: Lọc màng nhiễu từ thuật toán điền khuyết để đánh giá sát thực tế hơn, bổ sung thêm các đặc trưng 'Tương tác Vật lý' (ví dụ chia khoảng cách ra biển cho mực nước thượng nguồn) để định hướng vật lý rõ hơn cho AI, và cài đặt hàm tìm ngưỡng Cảnh báo tự động. 
> Dạ bài báo cáo tiến độ của em đến đây là hết, em xin phép lắng nghe ý kiến góp ý và định hướng tiếp theo từ Thầy ạ. Em cảm ơn Thầy."
