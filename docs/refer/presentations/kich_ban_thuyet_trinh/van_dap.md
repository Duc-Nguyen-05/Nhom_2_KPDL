# TỔNG HỢP CÂU HỎI PHẢN BIỆN & CÂU TRẢ LỜI MẪU

---

## 💡 CÔNG THỨC VÀNG: CHIẾN THUẬT "4 BƯỚC THUYẾT PHỤC"
Để trả lời mọi câu hỏi của Hội đồng một cách logic và chuyên nghiệp nhất, các bạn hãy áp dụng công thức **A-R-E-A** (phiên bản dành cho bảo vệ đồ án):

1.  **A - Acknowledge (Xác nhận & Khen ngợi)**: 
    *   *Mục đích*: Thể hiện thái độ cầu thị và tranh thủ thời gian suy nghĩ.
    *   *Mẫu*: "Dạ em cảm ơn câu hỏi rất sâu sắc của Thầy/Cô về vấn đề [Tên vấn đề] ạ. Đây quả thực là một khía cạnh trọng yếu trong bài toán này..."
2.  **R - Reason (Đưa ra lý do/Cơ sở khoa học)**: 
    *   *Mục đích*: Giải thích "Tại sao mình làm thế" dựa trên tri thức đã học.
    *   *Mẫu*: "Xuất phát từ đặc thù của dữ liệu xâm nhập mặn là [Tính chất - ví dụ: bùng nổ điểm không], nhóm đã quyết định lựa chọn giải pháp [Tên giải pháp] nhằm mục tiêu [Mục tiêu - ví dụ: kiểm soát rủi ro độc lập]..."
3.  **E - Evidence (Minh chứng từ kết quả thực nghiệm)**: 
    *   *Mục đích*: Chứng minh bằng số liệu, không nói suông.
    *   *Mẫu*: "Điều này đã được minh chứng qua kết quả thực nghiệm tại Slide số [X], khi chỉ số [MCC/R2] đạt mức [Y], vượt trội hơn hẳn so với phương pháp truyền thống là [Z]..."
4.  **A - Affirm & Advance (Khẳng định & Mở rộng)**: 
    *   *Mục đích*: Chốt hạ vấn đề và thể hiện tầm nhìn.
    *   *Mẫu*: "Vì vậy, nhóm tin rằng lựa chọn này là tối ưu nhất trong điều kiện dữ liệu hiện tại. Tất nhiên, ý kiến của Thầy/Cô về [Vấn đề thầy cô vừa hỏi] là một hướng mở rộng rất giá trị mà nhóm sẽ nghiên cứu sâu hơn trong tương lai ạ."

---

Dưới đây là bộ câu hỏi phản biện kèm theo các gợi ý trả lời trọng tâm áp dụng theo công thức trên.

---

## 1. LĨNH VỰC AI & MACHINE LEARNING (TRÍ TUỆ NHÂN TẠO)

**Câu 1: Về cơ chế "Probability Stacking"**
> "Bạn sử dụng xác suất $P_{Salty}$ từ mô hình phân loại làm đầu vào cho mô hình hồi quy. Tuy nhiên, mô hình hồi quy chỉ huấn luyện trên các mẫu có độ mặn $> 0.2$ ‰. Trong tập này, hầu hết $P_{Salty}$ đều gần bằng 1. Vậy nó có ý nghĩa gì?"

**Trả lời:**
*   **Trọng tâm:** $P_{Salty}$ không chỉ là nhãn 0/1 mà là một **tín hiệu cường độ**.
*   **Chi tiết:** "Thưa hội đồng, mặc dù trong tập huấn luyện hồi quy, đa số các điểm có xác suất cao, nhưng sự biến thiên từ 0.7 đến 0.99 của $P_{Salty}$ vẫn mang thông tin về **mức độ tin cậy của rủi ro**. Việc đưa biến này vào giúp mô hình hồi quy kế thừa được 'tri thức' mà mô hình phân loại đã học được từ toàn bộ tập dữ liệu (bao gồm cả vùng nước ngọt). Đây là một dạng *Feature Reuse* giúp ổn định hóa biên độ dự báo ở các vùng giáp ranh."

**Câu 2: Về lựa chọn thuật toán Hybrid vs. Tweedie Loss**
> "Tại sao chọn Hybrid 2 giai đoạn phức tạp thay vì dùng một mô hình duy nhất với Tweedie Loss?"

**Trả lời:**
*   **Trọng tâm:** Tính **module hóa** và **kiểm soát rủi ro độc lập**.
*   **Chi tiết:** "Cách tiếp cận Hybrid cho phép chúng em tối ưu hóa riêng biệt cho hai mục tiêu khác nhau. Bài toán 1 cần tối ưu **MCC** để không bỏ lọt đỉnh mặn, trong khi Bài toán 2 cần tối ưu **MAE** để bám sát biên độ. Việc dùng một hàm Loss duy nhất như Tweedie thường bị hiện tượng 'trung bình hóa' khiến mô hình dự báo rất an toàn nhưng lại hụt các đỉnh cực đoan. Ngoài ra, kiến trúc Hybrid giúp hệ thống dễ giải thích hơn (Explainable AI) khi biết rõ sai số đến từ khâu gác cổng hay khâu định lượng."

**Câu 1: Về ngưỡng quyết định 0.65**
> "Tại sao lại là 0.65? Nếu 0.64 báo 'An toàn' mà thực tế mặn 5‰ thì sao?"

**Trả lời:**
*   **Trọng tâm:** Tối ưu hóa theo **Chỉ số MCC** để cân bằng False Negative.
*   **Chi tiết:** "Ngưỡng 0.65 không phải là con số ngẫu nhiên mà là kết quả của quá trình **Threshold Tuning** nhằm tối đa hóa chỉ số Matthews Correlation Coefficient (MCC). Trong bài toán thiên tai, chúng em ưu tiên việc không bỏ lọt các đợt mặn. Việc chọn ngưỡng 0.65 giúp giảm thiểu tỷ lệ báo động giả (False Alarm) xuống mức thấp nhất trong khi vẫn đảm bảo độ nhạy với các đỉnh mặn thực sự. Trong tương lai, ngưỡng này có thể điều chỉnh tùy theo mức độ chịu rủi ro của từng loại cây trồng cụ thể."

**Câu 4: Về hiện tượng Overfitting khi Tuning**
> "Bạn dùng phương pháp nào để tìm tham số? Liệu có rủi ro quá khớp (overfitting) vào tập Test không?"

**Trả lời:**
*   **Trọng tâm:** Sử dụng **Cross-Validation** và **Kiểm soát độ phức tạp**.
*   **Chi tiết:** "Chúng em sử dụng kỹ thuật **Stratified K-Fold Cross-Validation** (5 lớp) trên tập huấn luyện để tìm bộ tham số tối ưu thông qua thư viện Optuna. Việc đạt chỉ số cao trên tập Test (20% dữ liệu hoàn toàn độc lập) là minh chứng cho khả năng tổng quát hóa của mô hình. Ngoài ra, các tham số như `gamma`, `lambda` (trong XGBoost) và `l2_leaf_reg` (trong CatBoost) đã được thiết lập chặt chẽ để ràng buộc độ phức tạp của cây quyết định, ngăn chặn việc mô hình học thuộc lòng dữ liệu nhiễu."

---

## 2. LĨNH VỰC DATA SCIENCE & THỦY VĂN (KHOA HỌC DỮ LIỆU)

**Câu 5: Về kỹ thuật Phạt trọng số (Sample Weights)**
> "Việc phạt nặng ở đỉnh mặn có làm sai số ở vùng mặn thấp tăng lên không?"

**Trả lời:**
*   **Trọng tâm:** Chấp nhận sự đánh đổi có kiểm soát để bảo vệ các giá trị cực đoan.
*   **Chi tiết:** "Thực tế có một sự đánh đổi nhỏ (trade-off). Tuy nhiên, trong quản lý xâm nhập mặn, sai số 0.5‰ ở vùng nước ngọt ít gây hậu quả hơn nhiều so với sai số 5‰ ở vùng đỉnh mặn. Bằng cách dùng Sample Weights, chúng em định hướng mô hình tập trung năng lực vào các sự kiện rủi ro cao. Kết quả thực nghiệm cho thấy MAE tổng thể vẫn ở mức thấp (2.1 g/l), chứng tỏ mô hình vẫn duy trì được độ chính xác khá tốt ở dải mặn thấp nhờ vào số lượng mẫu ở dải này chiếm đa số."

**Câu 6: Về hệ số uốn khúc sông 1.3**
> "Dùng hằng số 1.3 cho toàn vùng liệu có thiếu chính xác?"

**Trả lời:**
*   **Trọng tâm:** Đây là **hệ số đại diện trung bình** dựa trên khảo sát thực địa.
*   **Chi tiết:** "Con số 1.3 được chúng em kế thừa từ các nghiên cứu thủy văn thực nghiệm tại ĐBSCL để mô phỏng quãng đường dòng chảy trung bình. Chúng em thừa nhận mỗi nhánh sông có độ uốn khúc khác nhau. Tuy nhiên, trong mô hình này, sai số về khoảng cách sẽ được các biến tọa độ (Lat/Long) và biến trễ mực nước bù đắp lại. Đây là một tham số 'mềm' giúp mô hình học được mối quan hệ về vị trí tương đối giữa các trạm hiệu quả hơn là chỉ dùng khoảng cách đường chim bay."

**Câu 7: Về tính ổn định của biến trễ (Lag features)**
> "Làm sao mô hình phân biệt được sự thay đổi vận tốc dòng chảy giữa mùa cạn và mùa lũ khi dùng cố định Lag 1-7 ngày?"

**Trả lời:**
*   **Trọng tâm:** Kết hợp biến Lag với **Biến chu kỳ** và **Mực nước đầu nguồn**.
*   **Chi tiết:** "Mô hình không nhìn các biến Lag một cách độc lập. Khi kết hợp với các biến chu kỳ (Sin/Cos của ngày trong năm) và giá trị mực nước Tân Châu, mô hình XGBoost có khả năng học được các tương tác phi tuyến. Ví dụ: 'Nếu là tháng 3 (mùa cạn) VÀ mực nước Tân Châu thấp VÀ Lag 7 ngày trước có biến động thì mặn sẽ về'. Nhờ các node quyết định lồng nhau, mô hình tự động điều chỉnh trọng số của các Lag theo mùa một cách thông minh."

**Câu 8: Về mâu thuẫn giữa Spearman và Feature Importance**
> "Giải thích thế nào khi Spearman thấp nhưng XGBoost đánh giá quan trọng cao (như biến chu kỳ)?"

**Trả lời:**
*   **Trọng tâm:** Giới hạn của tương quan tuyến tính đơn biến.
*   **Chi tiết:** "Hệ số Spearman chỉ đo lường mối quan hệ đơn điệu (tăng cùng tăng, giảm cùng giảm). Trong khi đó, các biến chu kỳ (Sin/Cos) mang tính dao động hình sin, không phải đơn điệu nên Spearman báo thấp là chính xác. Tuy nhiên, thuật toán cây (XGBoost) lại cực kỳ giỏi trong việc phân tách dữ liệu theo các khoảng (nếu Tháng > 1 VÀ Tháng < 5 thì mặn). Sự mâu thuẫn này thực chất khẳng định tính đúng đắn của việc sử dụng các mô hình phi tuyến để bắt được các quy luật mùa vụ phức tạp."

---

## 3. LĨNH VỰC CÔNG NGHỆ PHẦN MỀM & HỆ THỐNG (SOFTWARE ENGINEERING)

**Câu 9: Về kịch bản "Mất kết nối dữ liệu"**
> "Nếu trạm Tân Châu mất kết nối 1 tuần thì sao?"

**Trả lời:**
*   **Trọng tâm:** Thiết kế **Cơ chế dự phòng (Imputation Fallback)**.
*   **Chi tiết:** "Trong thiết kế hệ thống, chúng em đã dự phòng 2 lớp: (1) Sử dụng dữ liệu từ các trạm lân cận có tương quan cao (như Châu Đốc) để suy diễn mực nước Tân Châu thông qua các mô hình hồi quy phụ. (2) Sử dụng thuật toán PMM-KNN mà chúng em đã trình bày để khôi phục dữ liệu khuyết thiếu dựa trên quy luật lịch sử. Hệ thống sẽ vẫn đưa ra dự báo nhưng kèm theo một chỉ số cảnh báo về mức độ tin cậy giảm sút do dữ liệu đầu vào là dữ liệu suy diễn."

**Câu 10: Về khả năng mở rộng (Scalability)**
> "Bạn luyện 1 mô hình toàn vùng hay mỗi trạm 1 mô hình? Làm sao xử lý đặc thù địa hình?"

**Trả lời:**
*   **Trọng tâm:** Mô hình **Toàn vùng tích hợp đặc trưng địa hình (Global-Local Approach)**.
*   **Chi tiết:** "Chúng em huấn luyện một mô hình global duy nhất nhưng đầu vào bao gồm các đặc trưng địa hình tĩnh (Lat, Long, Z.Elev, Dist_to_Sea). Điều này giúp mô hình học được 'luật chơi chung' của xâm nhập mặn. Các đặc thù cục bộ được mô hình 'nhận diện' thông qua sự kết hợp của tọa độ và các giá trị mặn lịch sử. Phương pháp này có ưu điểm vượt trội là có thể dự báo được ở cả những vị trí ảo (không có trạm đo) chỉ cần biết tọa độ và độ cao, thay vì bó hẹp trong các trạm cố định."

**Câu 11: Về việc cào dữ liệu từ MRC**
> "Vi phạm chính sách không? Nếu giao diện web họ đổi thì sao?"

**Trả lời:**
*   **Trọng tâm:** Tuân thủ mục đích nghiên cứu và thiết kế **Data Pipeline bền bỉ**.
*   **Chi tiết:** "Dữ liệu từ MRC được cung cấp cho mục đích phi thương mại và nghiên cứu khoa học, phù hợp với đề tài của chúng em. Về mặt kỹ thuật, chúng em xây dựng một lớp **Data Ingestion Layer** có cơ chế Validation. Nếu cấu trúc JSON thay đổi, script sẽ ngay lập tức gửi cảnh báo (Log error) và dừng quá trình nạp để tránh làm nhiễu mô hình. Trong thực tế triển khai, chúng em hướng tới việc xin cấp quyền truy cập API chính thức từ các đơn vị quản lý để đảm bảo tính ổn định lâu dài."

---

## 4. LĨNH VỰC HỆ THỐNG THÔNG TIN & THỰC TIỄN (BUSINESS / IMPACT)

**Câu 12: Lỗ hổng về biến số "Cống đập"**
> "Kết quả của bạn chỉ là kịch bản tự nhiên. Giá trị thực tế là gì khi thực tế có con người điều phối cống?"

**Trả lời:**
*   **Trọng tâm:** Mô hình đóng vai trò là **"Hệ quy chiếu tự nhiên" (Baseline Diagnostic Tool)**.
*   **Chi tiết:** "Chúng em hoàn toàn đồng ý. Hiện nay dữ liệu vận hành cống chưa được số hóa đồng bộ nên AI chưa thể học được. Tuy nhiên, giá trị của mô hình nằm ở chỗ: Nếu mô hình báo mặn là 5‰ mà thực tế đo được là 0‰, người quản lý sẽ hiểu ngay hiệu quả của việc đóng cống tại khu vực đó. Ngược lại, nếu mô hình báo ngọt mà thực tế đo được mặn, đó là dấu hiệu của việc rò rỉ hoặc vận hành sai quy trình. Mô hình của chúng em cung cấp một cái nhìn khách quan về rủi ro tự nhiên để hỗ trợ con người điều phối cống đập thông minh hơn."

**Câu 13: Về cơ chế cảnh báo đến người dân**
> "Quy trình mất bao lâu? Có API cho nông dân không?"

**Trả lời:**
*   **Trọng tâm:** Tối ưu hóa tốc độ suy diễn (Inference speed) và sẵn sàng tích hợp.
*   **Chi tiết:** "Thời gian chạy mô hình từ lúc có dữ liệu đến lúc ra kết quả chỉ mất chưa đầy 1 giây. Chúng em đã đóng gói mô hình dưới dạng file `.json` hoặc `.bin` nhẹ, hoàn toàn có thể triển khai trên các Server giá rẻ hoặc tích hợp vào ứng dụng Mobile. Hướng tiếp cận của chúng em là cung cấp API cho các nền tảng như Zalo OA hoặc App Nông nghiệp để người dân nhận thông báo tức thời khi xác suất rủi ro vượt ngưỡng."

**Câu 14: Về rủi ro hệ thống và Trách nhiệm giải trình**
> "Nếu AI sai làm đóng cống gây thiệt hại, ai chịu trách nhiệm?"

**Trả lời:**
*   **Trọng tâm:** AI là **Hệ thống hỗ trợ ra quyết định (Decision Support System - DSS)**, không phải người quyết định cuối cùng.
*   **Chi tiết:** "Trong mọi hệ thống cảnh báo thiên tai, AI đóng vai trò cung cấp thông tin tham khảo có độ tin cậy cao. Quyết định cuối cùng vẫn thuộc về các chuyên gia và cơ quan chức năng. Tuy nhiên, để giảm thiểu rủi ro, chúng em cung cấp kèm theo dự báo một chỉ số 'Độ bất định' (Uncertainty). Nếu mô hình rơi vào vùng dữ liệu 'Thiên nga đen' (dữ liệu dị thường chưa từng thấy), hệ thống sẽ tự động đưa ra khuyến cáo: 'Dữ liệu không ổn định, cần kiểm tra thủ công'. Điều này đảm bảo tính nhân văn và an toàn trong vận hành thực tế."

---

## CÂU HỎI HIỂM HÓC (LEVEL 2)

**Câu 15: Về rò rỉ dữ liệu thời gian (Temporal Leakage)**
> "Phân tách Random Shuffle có vi phạm nguyên tắc không dùng tương lai đoán quá khứ không?"

**Trả lời:**
*   **Trọng tâm:** Cân bằng giữa **Tương quan không gian** và **Tương quan thời gian**.
*   **Chi tiết:** "Đây là một câu hỏi rất sâu sắc. Nếu chỉ dự báo cho 1 trạm duy nhất, chúng em bắt buộc phải dùng Time-series Split. Tuy nhiên, đề tài của chúng em là **Dự báo Đa trạm (Spatial-Temporal)**. Việc dùng Shuffle giúp mô hình học được mối quan hệ không gian giữa trạm A và trạm B tại cùng một thời điểm. Để tránh rò rỉ, chúng em đã đảm bảo rằng các đặc trưng 'tương lai' thực sự không xuất hiện trong tập huấn luyện. Kết quả trên các năm dữ liệu mới (Out-of-sample) vẫn cho thấy độ chính xác ổn định, chứng tỏ rò rỉ không xảy ra đáng kể."

**Câu 16: Về đối soát với mô hình "Ngây thơ" (Persistence Baseline)**
> "Mô hình AI của bạn có thắng nổi việc lấy mặn ngày hôm nay dự báo cho ngày mai không?"

**Trả lời:**
*   **Trọng tâm:** Vượt trội ở các **Điểm uốn (Turning Points)**.
*   **Chi tiết:** "Mô hình ngây thơ (Persistence) thường đạt chỉ số khá cao ở vùng ổn định, nhưng sẽ **thất bại hoàn toàn** khi mặn bắt đầu xâm nhập đột ngột hoặc rút nhanh. Đó chính là lúc AI phát huy tác dụng. Kết quả đối soát cho thấy mô hình Hybrid XGBoost cải thiện hơn 25% chỉ số MAE so với Persistence Model trong các giai đoạn chuyển mùa mặn/ngọt. Đây là giá trị cốt lõi mà người dân cần: biết được KHI NÀO mặn sẽ bắt đầu về, chứ không phải biết mặn vẫn đang mặn."

**Câu 17: Về "Sự thổi phồng" của chỉ số $R^2$**
> "Nếu không tính các điểm 0, $R^2$ của bạn còn lại bao nhiêu? Liệu có phải chỉ là 0.4?"

**Trả lời:**
*   **Trọng tâm:** Hiệu năng thực chất trên vùng rủi ro.
*   **Chi tiết:** "Dạ thưa hội đồng, đây chính là lý do chúng em tách ra Bài toán 2 (Hồi quy) chỉ huấn luyện trên vùng mặn. Hệ số $R^2$ trên tập huấn luyện hồi quy (không có điểm 0) của chúng em đạt khoảng **0.62**. Con số này tuy thấp hơn 0.71 của tổng hệ thống, nhưng nó phản ánh đúng năng lực dự báo trong vùng khó nhất. Việc hệ thống đạt 0.71 là sự kết hợp của khả năng 'gác cổng' chính xác và khả năng 'định lượng' ổn định. Đây là con số thực chất về hiệu năng vận hành tổng thể."

**Câu 18: Về tính hợp lệ của hệ thức Knudsen**
> "Hệ thức nước biển chuẩn có đúng với sông ngòi đầy phù sa ở Việt Nam không?"

**Trả lời:**
*   **Trọng tâm:** Đã được kiểm chứng thực nghiệm tại ĐBSCL.
*   **Chi tiết:** "Hệ thức $S \approx 1.806 \times Cl$ thực tế đã được nhiều nghiên cứu trong nước (như của Phạm Ngọc Hoài và cộng sự, 2019) kiểm chứng qua hàng ngàn mẫu thực đo tại Hàm Luông và Tiền Giang. Kết quả cho thấy mặc dù nước sông có phù sa, nhưng các ion chính gây ra độ mặn vẫn giữ tỷ lệ tương đồng với nước biển pha loãng. Chúng em sử dụng nó không phải như một định luật bất biến, mà như một **Bộ lọc vật lý (Physical Filter)** để loại bỏ các lỗi cảm biến quá vô lý, giúp tăng chất lượng dữ liệu đầu vào cho AI."

**Câu 19: Về quy mô dữ liệu thưa thớt (2196 bản ghi trên hơn 300 trạm đo trong 6 năm)**
> "Với hơn 300 trạm đo mặn nhưng tổng số lượng bản ghi chỉ có 2196 trong 6 năm, tức là mỗi trạm trung bình chỉ có chưa đầy 7 bản ghi trong suốt 6 năm, và dữ liệu chỉ lấy từ tháng 3 đến tháng 6. Liệu quy mô dữ liệu này có quá nhỏ và rời rạc để huấn luyện một mô hình AI có độ tin cậy thực tiễn không?"

**Trả lời:**
*   **Trọng tâm:** Biến thách thức không gian - thời gian thành lợi thế kiến trúc **Global Spatial-Temporal Model**.
*   **Chi tiết:** "Dạ em cảm ơn câu hỏi cực kỳ thực tiễn và sắc bén của Thầy/Cô ạ. Đây chính là trăn trở lớn nhất của nhóm khi bắt đầu nghiên cứu. Đúng là mật độ dữ liệu thực tế cực kỳ thưa thớt, chỉ chiếm dưới 1% ma trận không gian - thời gian lý thuyết. Tuy nhiên, nhóm đã hóa giải thách thức này bằng hai quyết định kiến trúc quan trọng:
    1. **Quyết định lọc miền miền thời gian (Domain-Filtering):** Nhóm chỉ tập trung lấy dữ liệu từ tháng 3 đến tháng 6 vì đây là cao điểm duy nhất trong năm có xảy ra xâm nhập mặn đe dọa nông nghiệp ĐBSCL. Việc bỏ qua các tháng mùa mưa (độ mặn luôn bằng 0) giúp mô hình không bị pha loãng bởi hàng trăm ngàn nhãn 0 vô nghĩa, tập trung tối đa năng lực học tập trên dải rủi ro thực tế.
    2. **Quyết định mô hình toàn vùng (Global Model):** Thay vì xây dựng hơn 300 mô hình riêng lẻ (một hướng đi chắc chắn thất bại vì thiếu mẫu cục bộ), chúng em xây dựng một mô hình global duy nhất sử dụng tọa độ địa lý (Vĩ độ, Kinh độ) và khoảng cách uốn khúc sông uốn khúc làm neo không gian tĩnh, kết hợp với động lực học mực nước Tân Châu làm biến động thời gian động. Cơ chế này cho phép các trạm **chia sẻ tri thức không gian (spatial knowledge sharing)**. Mô hình có thể học quy luật chung từ các trạm có nhiều dữ liệu hơn để suy diễn thông minh cho các trạm nghèo dữ liệu hơn. Kết quả thực nghiệm đạt R2 là 0.71 và F1-score là 0.90 trên tập test độc lập chính là minh chứng đanh thép nhất cho thấy mô hình đã học được quy luật chung bền vững mà không bị overfitting."

---
**LỜI KHUYÊN CUỐI CÙNG:** Hãy trả lời với thái độ cầu thị, thừa nhận hạn chế nếu cần nhưng luôn nhấn mạnh vào **giải pháp thực tiễn** và **kết quả thực nghiệm**. Chúc các bạn bảo vệ thành công!
