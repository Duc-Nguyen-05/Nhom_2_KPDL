# CHƯƠNG 1: CƠ SỞ LÍ THUYẾT

## Động lực học sông ngòi và lan truyền thủy triều

Quá trình xâm nhập mặn tại vùng ĐBSCL là kết quả của sự tương tác phức tạp giữa hai hệ thống lực đối nghịch: lực đẩy từ biển và lực cản từ lục địa. Thuyết lan truyền thủy triều xác định rằng chế độ bán nhật triều không đều từ biển Đông và nhật triều từ biển Tây đóng vai trò là động lực chính mang khối nước mặn vào sâu trong đất liền [17].

Biên độ triều đóng vai trò quyết định; trong đó các kỳ triều cường vào ngày rằm và mùng một âm lịch hàng tháng thường ghi nhận ranh mặn lấn sâu nhất. Hiện tượng này xảy ra do áp lực triều đạt giá trị cực đại trong các chu kỳ thiên văn định kỳ.

Ngược lại, lưu lượng nước ngọt từ thượng nguồn đóng vai trò là lực đẩy ngược, ngăn chặn sự xâm nhập của nước mặn. Theo nguyên lý độ trễ thời gian, biến động mực nước tại trạm đầu nguồn Tân Châu không tác động ngay lập tức mà có độ trễ nhất định khi lan truyền xuống hạ lưu [11], [8].

Đối với các trạm khu vực giữa lưu vực như Cần Thơ hay Vĩnh Long, độ trễ thường kéo dài từ một đến ba ngày. Trong khi đó, tại các khu vực ven biển như Sóc Trăng hay Bến Tre, tác động của lưu lượng thượng nguồn có thể trễ từ năm đến bảy ngày. Việc định lượng chính xác các khoảng trễ này là cơ sở cốt lõi để mô hình học máy nhận diện các tín hiệu cảnh báo sớm dựa trên dữ liệu thượng nguồn.

Ngoài ra, hình thái uốn khúc của hệ thống kênh rạch khiến khoảng cách lan truyền dòng chảy thực tế dài hơn đáng kể so với khoảng cách địa lý tuyến tính. Để định lượng chính xác sự suy giảm nồng độ mặn và áp lực nước ngọt trên đường truyền, khoảng cách địa lý giữa hai tọa độ trên bề mặt cầu được tính toán thông qua công thức Haversine:

$$2R \arcsin \left( \sqrt{\sin^2 \left( \frac{\phi_2 - \phi_1}{2} \right) + \cos \phi_1 \cos \phi_2 \sin^2 \left( \frac{\lambda_2 - \lambda_1}{2} \right)} \right) \tag{1 - 1}$$

Trong đó, $R$ là bán kính trung bình của Trái Đất, $\phi_1, \phi_2$ là vĩ độ và $\lambda_1, \lambda_2$ là kinh độ của hai điểm. Khoảng cách dòng chảy thực tế sau đó được ước tính bằng cách nhân khoảng cách đường chim bay $d$ với hệ số uốn khúc của sông (tỷ lệ giữa chiều dài dòng chảy thực tế và chiều dài đường chim bay). Việc đánh giá chính xác tham số này giúp hệ thống mô phỏng sát với thực tế mức độ pha loãng của nồng độ mặn.

## Cơ sở hóa học thủy vực và kỹ thuật điền khuyết số liệu

Do đặc thù của mạng lưới quan trắc thủy văn thường xuyên đối mặt với các lỗi cảm biến, gián đoạn truyền tin hoặc hư hỏng thiết bị, nghiên cứu yêu cầu xây dựng các thuật toán điền khuyết số liệu có tính khoa học để đảm bảo tính toàn vẹn của chuỗi dữ liệu đầu vào.

### Quy tắc bảo toàn pha trộn và hệ thức Knudsen

Trong vật lý hải dương và hóa học thủy vực, nồng độ các ion chính trong nước lợ tại vùng cửa sông tuân theo nguyên lý bảo toàn tỷ lệ. Sự biến động nồng độ mặn hoàn toàn phụ thuộc vào tỉ lệ hòa trộn vật lý giữa khối nước biển và nước ngọt. Hệ thức Knudsen xác định mối tương quan tuyến tính chặt cụ thể giữa độ mặn tổng số ($S$, đơn vị ‰) và hàm lượng ion Clorua ($Cl^-$, đơn vị ‰) theo tiêu chuẩn Bảng Thủy văn Quốc tế kế thừa qua các nghiên cứu đặc trưng tại ĐBSCL [12]:

$$S(\text{‰}) = 1.80655 \times Cl(\text{‰}) \tag{1 - 2}$$

Hệ thức Knudsen đóng vai trò là bộ lọc kiểm chứng vật lý tinh vi. Hệ thống đối soát tự động giá trị đo từ hai cảm biến độc lập; nếu tỷ lệ $S/Cl$ chênh lệch quá mức cho phép, bộ lọc sẽ loại bỏ dữ liệu nhiễu. Đồng thời, nghiên cứu áp dụng kỹ thuật nội suy chéo để sử dụng hàm lượng Clorua phục hồi độ mặn, nhằm tối ưu hóa lượng thông tin hiện có [5], [12].

### Thuật toán so khớp đặc trưng ngẫu nhiên

Đối với các đợt đứt gãy số liệu dài ngày từ các trạm mực nước biên, mô hình áp dụng phương pháp So khớp đặc trưng thay vì lấy giá trị trung bình đơn thuần nhằm bảo toàn phương sai tự nhiên. Khoảng cách tương đồng $d$ giữa thời điểm khuyết dòng và các thời điểm lịch sử được tính toán trên không gian đa chiều:

$$d(x_i, x_j) = \sqrt{\sum_{k=1}^n (x_{ik} - x_{jk})^2} \tag{1 - 3}$$

Áp dụng nguyên lý của thuật toán So khớp Trung bình Dự đoán, hệ thống tìm ra năm ứng viên lịch sử có độ tương đồng cao nhất và tiến hành chọn mẫu ngẫu nhiên để điền khuyết [18]. Phương pháp này duy trì được hình dáng phân phối xác suất của số liệu thực địa, đảm bảo dữ liệu phục hồi không bị làm phẳng mà mang đầy đủ tính biến thiên của dòng chảy tự nhiên [5].

### Kỹ thuật trích xuất đặc trưng không gian và thời gian

Để nâng cao khả năng học của hệ thống, nghiên cứu mã hóa tri thức cơ sở về thời gian theo không gian tuần hoàn. Kỹ thuật mã hóa vòng tròn chuyển đổi số ngày trong năm ($t$, từ 1 đến 365) thành các tọa độ trên đường tròn đơn vị thông qua các hàm lượng giác:

$$\text{Day}_{\sin} = \sin\left(\frac{2\pi \cdot t}{365}\right) \tag{1 - 4}$$

$$\text{Day}_{\cos} = \cos\left(\frac{2\pi \cdot t}{365}\right) \tag{1 - 5}$$

Kỹ thuật này giúp mô hình nhận diện được tính mùa vụ trơn tru, thay vì coi ngày đầu năm và ngày cuối năm là hai khoảng cách rời rạc trên trục thời gian [6], [19]. Ngoài ra, nghiên cứu tính toán các biến động dị thường bằng cách loại bỏ giá trị quy luật lịch sử trung bình thường kỳ:

$$\text{Anomaly} = \text{Value}_{\text{current}} - \text{Mean}_{\text{historical\_daily}} \tag{1 - 6}$$

Phương pháp triệt tiêu đường nền này giúp lọc bỏ các hiện tượng thay đổi theo mùa dập khuôn. Trí tuệ nhân tạo sẽ tập trung hoàn toàn vào các tín hiệu cảnh báo cực đoan do tác động của đợt hạn mặn nghiêm trọng hay sự vận hành bất thường của hồ chứa thượng nguồn [20], [1].

## Kiến trúc mô hình máy học: Tích hợp Cảnh báo và Dự báo

Dữ liệu nồng độ mặn tại các trạm nội đồng mang bản chất phân bố bùng nổ điểm không (zero-inflated), do mạng lưới sông ngòi phần lớn thời gian trong năm hoàn toàn là nước ngọt. Các mô hình hồi quy truyền thống thường thất bại trong việc học định lượng đa số điểm dữ liệu không có mặn, gây ra sai số hệ thống tích lũy [16].

Báo cáo đề xuất ứng dụng kiến trúc thuật toán lai giải quyết đồng thời hai bài toán:
- **Bài toán 1 - Phân lớp cảnh báo**: Đóng vai trò lớp rào chắn gác cổng. Bộ phân loại nhị phân thực hiện định hướng tập dữ liệu để xác định xác suất rủi ro xảy ra xâm nhập mặn $P(S \ge 0.5)$.
- **Bài toán 2 - Hồi quy biên độ**: Đảm nhiệm chức năng tính toán giá trị nồng độ cụ thể $E[S \mid S \ge 0.5]$ dựa trên các không gian dữ liệu mặn thực sự mà bài toán phân lớp đã sàng lọc.

Nhằm hóa giải tình trạng mất cân bằng dữ liệu, nghiên cứu áp dụng tỷ lệ trọng số bù trừ động trong quá trình huấn luyện. Việc ép hệ số trọng tài nghịch đảo giúp thuật toán phân lớp nhạy bén hơn, tránh bỏ sót các đợt mặn hiếm gặp [5]. Sản phẩm đầu ra dự báo cuối là sự tích hợp theo chuỗi xác suất Markov:

$$\text{Prediction} = I(P(S \ge 0.5) > \tau) \times E[S \mid S \ge 0.5] \tag{1 - 7}$$

Trong đó các thành phần và biến số được giải thích chi tiết như sau:
- $\text{Prediction}$: Giá trị nồng độ mặn dự báo cuối cùng.
- $I()$: Hàm chỉ thị (Indicator function), nhận giá trị $1$ nếu biểu thức điều kiện bên trong là đúng (tức là khi xác suất xảy ra xâm nhập mặn lớn hơn ngưỡng quyết định $\tau$), và nhận giá trị $0$ nếu biểu thức điều kiện sai.
- $P(S \ge 0.5)$: Xác suất xảy ra hiện tượng xâm nhập mặn (được định nghĩa khi độ mặn $S \ge 0.5\text{ ‰}$).
- $\tau$: Ngưỡng xác suất phân lớp quyết định (decision threshold) để đưa ra quyết định cảnh báo.
- $E[S \mid S \ge 0.5]$: Giá trị kỳ vọng toán học (nồng độ mặn dự báo trung bình) của nồng độ mặn trong trường hợp xảy ra xâm nhập mặn thực sự ($S \ge 0.5\text{ ‰}$).
- $S$: Độ mặn tổng số (đơn vị ‰).

## Nguyên lý tối ưu hóa trong thuật toán XGBoost

Hệ thống tính toán nền tảng dựa trên XGBoost, tối đa hóa mục tiêu thông qua kiểm soát quá khớp tinh gọn:

$$\mathcal{L}(\phi) = \sum_i l(\hat{y}_i, y_i) + \sum_k \Omega(f_k) \tag{1 - 8}$$

Với $\Omega(f) = \gamma T + \frac{1}{2} \lambda \|w\|^2$ là thành phần chính quy hóa giúp ràng buộc số lượng và độ sâu của các mạng lưới cây định danh.

Thuật toán sử dụng phép khai triển chuỗi Taylor bậc hai để xấp xỉ hàm thiệt hại rủi ro. Bằng cách sử dụng dòng thông tin độ cong ma trận Hessian, hệ thống tính toán kết quả độ lợi phân nhánh phục vụ việc xây dựng từng nhánh mạng lưới quyết định [23]:

$$\text{Gain} = \frac{1}{2} \left[ \frac{G_L^2}{H_L + \lambda} + \frac{G_R^2}{H_R + \lambda} - \frac{(G_L + G_R)^2}{H_L + H_R + \lambda} \right] - \gamma \tag{1 - 9}$$

Đặc biệt, cơ cấu nhận biết dữ liệu thưa thớt tự nhiên của XGBoost giúp hệ thống phản ứng nhanh nhạy và chịu lỗi tốt. Khi cây quyết định chạm tới một điểm dữ liệu không xác định, hệ thống tự động gán phân dòng này vào hướng mặc định tối ưu độ lợi tốt nhất [21].

## Nguyên lý hoạt động của thuật toán CatBoost và Logistic Regression

### Thuật toán CatBoost

CatBoost là thuật toán học máy tiên tiến thuộc họ Gradient Boosting, được thiết kế để giải quyết hiện tượng rò rỉ mục tiêu (target leakage) và thiên lệch dự báo (prediction shift). Cốt lõi của thuật toán là kỹ thuật Ordered Boosting (Tăng cường có thứ tự), trong đó mô hình tạo ra các hoán vị ngẫu nhiên của tập huấn luyện và tính toán giá trị mục tiêu của một mẫu chỉ dựa trên các mẫu lịch sử đứng trước nó. Cơ chế này loại bỏ hoàn toàn sự thiên vị và chống quá khớp mạnh mẽ. Cùng với cấu trúc cây quyết định đối xứng, CatBoost duy trì tính ổn định cao và giảm thiểu thời gian suy luận.

### Thuật toán Logistic Regression

Logistic Regression được sử dụng làm mô hình cơ sở (Baseline) nhờ khả năng diễn giải minh bạch. Thuật toán phân lập không gian đặc trưng bằng một ranh giới quyết định tuyến tính và sử dụng hàm kích hoạt Sigmoid để nén kết quả dự báo thành xác suất phân lớp trong khoảng [0,1].
$$P(Y = 1 \mid X) = \frac{1}{1 + e^{-(\beta_0 + \beta_1 X_1 + \dots + \beta_n X_n)}} \tag{1 - 10}$$

Trong đó, tập trọng số $\beta$ được tối ưu hóa thông qua phương pháp Maximum Likelihood Estimation. Mặc dù có tốc độ hội tụ nhanh, giới hạn tuyến tính khiến thuật toán này gặp khó khăn khi mô phỏng các tương tác thủy động lực học phi tuyến phức tạp.

## Các chỉ số đánh giá mô hình

Nghiên cứu thiết lập quy chuẩn kiểm định thông qua hệ thống gồm bốn trụ cột đánh giá chuyên sâu nhằm định lượng chuẩn xác hiệu năng dự báo. Các chỉ số này phản ánh trực tiếp ranh giới an toàn trong quản trị tài nguyên nước.

### 1.7.1. Chỉ số đánh giá năng lực hồi quy cường độ mặn

- **Hệ số xác định ($R^2$)**: Đo lường tỷ lệ phương sai của giá trị nồng độ mặn được giải thích bởi sự kết hợp của các đặc trưng đầu vào động lực học:

$$R^2 = 1 - \frac{\sum_{i=1}^n (y_i - \hat{y}_i)^2}{\sum_{i=1}^n (y_i - \bar{y}_i)^2} \tag{1 - 9}$$

- **Sai số tuyệt đối trung bình (MAE)**: Đo lường khoảng cách tuyệt đối trung bình giữa giá trị dự báo và thực đo theo hàm lượng phần nghìn (‰):

$$MAE = \frac{1}{n} \sum_{i=1}^n |y_i - \hat{y}_i| \tag{1 - 10}$$

### 1.7.2. Chỉ số chuyên sâu cho dữ liệu bùng nổ điểm không

Do hiện tượng bùng nổ điểm không, nghiên cứu bổ sung độ chính xác cân bằng, hệ số tương quan Matthews để đánh giá thực chất sức mạnh mô hình. MCC đóng vai trò là tuyến phòng ngự thống kê cao nhất, chỉ đạt giá trị tối ưu khi hệ thống biểu hiện xuất sắc đồng đều trên mọi phân vùng của ma trận nhầm lẫn. 
