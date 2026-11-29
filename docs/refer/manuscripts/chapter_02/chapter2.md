# CHƯƠNG 2: XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ KẾT QUẢ DỰ BÁO

Chương này trình bày quy trình chuyển hóa dữ liệu thô hiện trường thành tập dữ liệu chuẩn hóa phục vụ phân tích. Trọng tâm là sự kết hợp giữa quy luật thủy văn và thuật toán học máy để khôi phục các giá trị khuyết thiếu một cách khách quan, từ đó thiết lập hệ thống dự báo chuyên biệt tối ưu hóa nồng độ mặn theo các ràng buộc vật lý thực tế.

## 2.1. Nghiên cứu và xử lý dữ liệu

### Thu thập dữ liệu

Quá trình thu thập dữ liệu đóng vai trò nền tảng, cung cấp thông tin đầu vào thiết yếu để xây dựng và hiệu chỉnh hệ thống dự báo. Nhằm đảm bảo tính khách quan và độ chính xác của mô hình học máy, bộ dữ liệu phục vụ nghiên cứu được tổng hợp từ nhiều nguồn tin cậy với quy mô không gian và thời gian được xác định rõ ràng.

**1. Nguồn cung cấp dữ liệu**
Toàn bộ dữ liệu phục vụ nghiên cứu được thu thập và tổng hợp từ các cơ quan quản lý chuyên trách nhằm đảm bảo tính chính xác và độ tin cậy khoa học. Cụ thể:
- **Dữ liệu khí tượng thủy văn & độ mặn:** Được cấp phép và khai thác từ [Ghi tên cơ quan, ví dụ: Tổng cục Khí tượng Thủy văn / Viện Khoa học Thủy lợi miền Nam / Đài Khí tượng Thủy văn khu vực Nam Bộ...].
- **Dữ liệu địa hình và không gian:** Được trích xuất thông qua [Ghi tên nguồn, ví dụ: Bản đồ số của Cục Đo đạc, Bản đồ và Thông tin địa lý Việt Nam / Hệ thống Google Earth / Mô hình DEM...].

**2. Phạm vi thời gian và không gian**
- **Chuỗi thời gian:** Dữ liệu được trích xuất liên tục từ [Năm bắt đầu] đến [Năm kết thúc]. Tần suất thu thập được chuẩn hóa theo độ phân giải [Ghi tần suất, ví dụ: 1 giờ/lần hoặc 1 ngày/lần], đảm bảo đủ mật độ để mô hình nắm bắt được các dao động chu kỳ của triều cường và mùa lũ.
- **Phạm vi không gian:** Hệ thống trạm quan trắc trải dài từ thượng nguồn đến các vùng cửa sông ven biển, cụ thể:
  - Trạm thượng nguồn: [Ghi tên trạm, ví dụ: Trạm Tân Châu, Châu Đốc...] cung cấp dữ liệu thủy văn cơ sở định hình áp lực dòng chảy.
  - Trạm hạ lưu/ven biển: [Ghi danh sách trạm hoặc vùng đo mặn, ví dụ: dọc theo các nhánh sông Tiền, sông Hậu...] cung cấp số liệu thực đo về độ mặn để đánh giá tương tác động lực học.

**3. Chi tiết các thông số thu thập**
Dữ liệu thô thu thập được phân nhóm theo hai khía cạnh chính: Thủy - động lực học và Địa hình không gian. Việc phân loại này giúp nhận diện rõ vai trò của từng biến số trong phương trình xâm nhập mặn.

| Nhóm thông số | Ký hiệu / Biến | Mô tả chi tiết | Đơn vị đo | Nguồn cung cấp |
| :--- | :--- | :--- | :--- | :--- |
| **Thủy văn thượng nguồn** | Water Level (WL) | Mực nước đo tại trạm đầu nguồn (Tân Châu) | [Ví dụ: cm] | [Tên cơ quan/tổ chức, ví dụ: Tổng cục KTTV] |
| **Chất lượng nước hạ lưu** | Độ mặn ($S$) | Nồng độ mặn thực đo tại các trạm nội đồng và cửa sông ven biển | [Ví dụ: ‰] | [Nguồn cấp dữ liệu mặn] |
| | Nồng độ Chloride ($Cl^-$) | Tham số phụ trợ dùng để đối chiếu chéo và khôi phục nồng độ mặn | [Ví dụ: mg/l] | [Nguồn cấp dữ liệu] |
| | TSS | Nồng độ chất rắn lơ lửng, phản ánh khác biệt về nền trầm tích | [Ví dụ: mg/l] | [Nguồn cấp dữ liệu] |
| **Không gian & Địa hình** | Vĩ độ, Kinh độ | Tọa độ địa lý của trạm, dùng để tính toán khoảng cách lan truyền | Độ thập phân | [Ví dụ: Google Earth / Cục Đo đạc] |
| | Độ cao (`Z.Elev`) | Cao độ tuyệt đối của khu vực đặt trạm đo so với mực nước biển | [Ví dụ: m] | [Nguồn cấp dữ liệu cao độ] |

**4. Phương pháp thu thập và hiện trạng dữ liệu**
Toàn bộ dữ liệu được thu thập thông qua [Mô tả chi tiết phương thức, ví dụ: hệ thống API tự động / công văn yêu cầu cấp số liệu / phần mềm quản lý trạm quan trắc...].

Mặc dù được cung cấp từ các cơ quan chuyên trách, dữ liệu thô trong môi trường thực tế không tránh khỏi những hạn chế cố hữu. Các thiết bị cảm biến ngoài hiện trường thường xuyên bị ảnh hưởng bởi [Ghi lý do, ví dụ: điều kiện thời tiết khắc nghiệt, lỗi bảo trì định kỳ, hoặc sự gián đoạn đường truyền tín hiệu]. Hệ quả là chuỗi thời gian nguyên bản xuất hiện nhiều giá trị nhiễu và các khoảng trống dữ liệu (missing values). Việc ghi nhận rõ phương pháp thu thập và những khiếm khuyết nguyên thủy này là tiền đề bắt buộc, đặt ra yêu cầu phải tiến hành quy trình làm sạch và khôi phục dữ liệu nghiêm ngặt trước khi lồng ghép vào mô hình trí tuệ nhân tạo.

### Làm sạch và khôi phục dữ liệu

Dữ liệu quan trắc tại các trạm thường chứa sai sót từ thiết bị hoặc lỗi nhập liệu. Tác giả thực hiện quy trình chuẩn hóa gồm: ép kiểu số thực cho các trường định lượng (tọa độ, nồng độ mặn, nồng độ Chloride, TSS), xử lý ký tự lạ thành giá trị khuyết (NaN) và đồng bộ định dạng thời gian (datetime) để trích xuất đặc tính mùa vụ.

Nghiên cứu áp dụng kiểm tra chéo vật lý giữa nồng độ mặn ($S$) và Chloride ($Cl^-$) để loại bỏ nhiễu cảm biến:

$$(S > 0 \land Cl^- = 0) \lor (Cl^- > 0 \land S = 0) \Rightarrow \{S, Cl^-\} \to \text{NaN} \quad (2 - 1)$$

Quy trình khôi phục dữ liệu ưu tiên tri thức thủy văn:
- **Nội suy chéo vật lý**: Nếu khuyết một trong hai biến S hoặc Cl, giá trị còn lại được tính qua hệ thức Knudsen [12]: $S = 1, 80665 \times Cl$.
- **Nội suy tuyến tính**: Áp dụng cho các khoảng khuyết ngắn trong ngày (tối đa 3 ngày). Các ô trống biên được xử lý bằng phương pháp điền tiến và điền lùi.
- **Điền khuyết bằng Stochastic PMM-KNN**: Đối với mực nước, nghiên cứu sử dụng thuật toán so khớp trung bình dự đoán ngẫu nhiên (PMM) [18] kết hợp K-láng giềng gần nhất (KNN) [22]. Phương pháp này giúp bảo toàn biến động tự nhiên thay vì làm phẳng dữ liệu như nội suy truyền thống.
 
*Hình 1: So khớp mật độ (KDE) của mực nước trước và sau khi khôi phục.*
*Nguồn: Tác giả tự thực hiện từ dữ liệu thực nghiệm.*

Dựa trên kết quả trực quan hóa tại Hình 1, nghiên cứu rút ra các đánh giá về hiệu quả của thuật toán:
- **Tính tương đồng về phân phối**: Hàm mật độ sau khi điền khuyết (vùng đỏ) bám sát dữ liệu gốc (đường xanh). Thuật toán nắm bắt tốt đặc trưng thủy văn tại trạm Tân Châu.
- **Bảo toàn xu hướng chung**: Phạm vi cực trị và vị trí các đỉnh mật độ chính hoàn toàn nhất quán với dữ liệu gốc, đảm bảo không làm lệch xu hướng vận động tự nhiên của dòng chảy.
- **Tái tạo cấu trúc đa đỉnh**: Cơ chế chọn mẫu ngẫu nhiên giúp tránh hiện tượng hội tụ về giá trị trung bình, bảo toàn tính chân thực cho bộ dữ liệu huấn luyện.

### Kỹ thuật trích xuất đặc trưng

Sau khi hoàn tất quá trình điền khuyết, bộ dữ liệu được tiến hành trích xuất đặc trưng nhằm lồng ghép các tri thức vật lý và thủy động lực học vào hệ thống dự báo. Quy trình này bao gồm các nhóm đặc trưng sau:
- **Đặc trưng không gian và địa hình**: Tọa độ (kinh độ, vĩ độ) và độ cao địa hình (`Z.Elev`) được sử dụng để định vị không gian. Khoảng cách từ trạm đo tới biển gần nhất và khoảng cách đến trạm đầu nguồn Tân Châu được tính toán dựa trên công thức Haversine (1 - 1). Để phản ánh đúng quãng đường di chuyển của dòng chảy, khoảng cách tới trạm Tân Châu được nhân với hệ số uốn khúc của sông (giá trị thực nghiệm bằng 1,3 – tương đương tỷ lệ giữa chiều dài thực tế của dòng sông và chiều dài đường chim bay). Các thông số này giúp mô hình tự động nhận diện ranh giới mặn - ngọt thay vì phải phân tách mô hình theo từng vùng địa lý cục bộ.
- **Đặc trưng chu kỳ tuần hoàn**: Các thông tin thời gian (tháng, ngày thứ mấy trong năm) được đưa vào hệ thống nhằm cung cấp cơ sở để mô hình tự học tính quy luật của các mùa mưa và mùa khô.
- **Đặc trưng biến trễ mực nước (Lag features)**: Mực nước tại trạm Tân Châu được trích xuất thêm các giá trị trễ từ 1 đến 7 ngày. Các biến này đóng vai trò mô phỏng thời gian lưu chuyển dòng chảy từ thượng nguồn xuống hạ lưu, cung cấp tầm nhìn động lực học thay vì chỉ là các phép đo tĩnh tại một thời điểm.
- **Đặc trưng thống kê trượt (Rolling statistics)**: Để nắm bắt xu hướng vận động tổng thể của dòng chảy trong ngắn hạn, hệ thống tính toán thêm các thông số thống kê của mực nước Tân Châu trong cửa sổ 7 ngày gần nhất, bao gồm giá trị trung bình (`mean_7d`), độ lệch chuẩn (`std_7d`) và giá trị cực đại (`max_7d`). Các biến số này kết hợp cùng biến trễ giúp mô hình nhận diện được cường độ và sự ổn định của lực đẩy nước ngọt trước khi lan truyền xuống vùng cửa sông.
- **Đặc trưng dị thường (Anomaly features)**: Sự biến động của hệ thống được định lượng thông qua việc loại bỏ giá trị nền. Mức độ dị thường của mực nước Tân Châu được tính bằng cách lấy giá trị thực tế trừ đi mức trung bình lịch sử của cùng ngày đó qua các năm, giúp mô hình nhạy bén hơn trước các đợt hạn hán hoặc xả lũ [19]. Nồng độ chất rắn lơ lửng (TSS) cũng được chuẩn hóa bằng cách trừ đi trung bình tháng, nhằm khử đi sự khác biệt về nền trầm tích tự nhiên.
- **Đặc trưng tương tác động lực học**: Xâm nhập mặn là quá trình giằng co giữa hai lực đối nghịch. Để biểu diễn tương quan này, nghiên cứu đề xuất biến tương tác động lực học, được tính bằng khoảng cách tới biển chia cho áp lực dị thường của mực nước Tân Châu ở độ trễ 5 ngày. Biến số này là đại diện toán học trực tiếp cho sự lấn át của thủy triều so với áp lực đẩy lùi từ thượng nguồn.

### Đánh giá tương quan và mức độ quan trọng của đặc trưng

Việc chọn lọc đặc trưng đầu vào đóng vai trò quyết định đến hiệu năng của hệ thống trí tuệ nhân tạo. Tuy nhiên, xâm nhập mặn là một quá trình đa chiều phức tạp. Nghiên cứu tiến hành đánh giá đồng thời qua hai lăng kính: Phân tích tương quan đơn biến (Spearman) và Độ quan trọng đặc trưng đa chiều (XGBoost Feature Importance) nhằm giảm thiểu độ lệch của từng phương pháp riêng lẻ.

![Hình 2: Ma trận tương quan Spearman giữa nồng độ mặn và các đặc trưng](../images/Spearman.png)
*Hình 2: Ma trận tương quan Spearman giữa nồng độ mặn và các đặc trưng.*
*Nguồn: Kết quả phân tích từ bộ dữ liệu thực nghiệm.*

#### Phân tích tương quan đơn biến (Spearman)

Hệ số Spearman ($\rho$) (Hình 2) đo lường sự phụ thuộc tuyến tính hoặc phi tuyến đơn điệu giữa từng đặc trưng và nồng độ mặn. Kết quả cho thấy:
- **Sự chi phối của không gian**: Khoảng cách tới biển (`Dist_to_Sea_Nearest`) và vĩ độ (`latitude`) ghi nhận mức tương quan nghịch và thuận mạnh nhất. Điều này minh chứng quy luật vật lý: xâm nhập mặn tiến sâu theo trục Bắc - Nam và cường độ suy giảm nhanh chóng khi đi sâu vào nội đồng.
- **Lực đẩy đối kháng tức thời**: Mực nước Tân Châu và đặc biệt là độ dị thường của ngày trước đó (`TanChau_lag1_Anomaly`) có tương quan nghịch rõ rệt, xác nhận vai trò của dòng chảy nước ngọt như một bức tường cản mặn.
- **Giới hạn của tương quan đơn điệu**: Các biến chu kỳ tuần hoàn (`DayOfYear_sin`, `Month_sin`) có mức tương quan cực kỳ thấp. Tuy nhiên, thực tế xâm nhập mặn mang tính mùa vụ rất rõ rệt. Sự mâu thuẫn này xuất phát từ bản chất của hệ số Spearman không thể nhận diện các hàm quan hệ dao động hình sin, đòi hỏi sự can thiệp của thuật toán dạng cây quyết định.

![Hình 3: Đánh giá mức độ quan trọng của đặc trưng (Feature Importance)](../images/Feature%20importance.png)
*Hình 3: Đánh giá mức độ quan trọng của đặc trưng (Feature Importance).*
*Nguồn: Kết quả trích xuất từ thuật toán XGBoost.*

#### Đánh giá độ quan trọng đa chiều

Biểu đồ Feature Importance (Hình 3) khắc phục trực tiếp các khiếm khuyết của phân tích tương quan truyền thống, cung cấp cơ chế chọn lọc tinh vi thông qua độ lợi thông tin (Information Gain):
- **Bắt giữ tương tác phi tuyến và không gian**: Khác với kết quả của Spearman, XGBoost xếp hạng các biến thời gian (sin/cos) ở mức quan trọng cao, giúp hệ thống tự động khóa biên độ mặn - ngọt theo đúng chu kỳ mùa vụ. Tương tự, biến tương tác động lực học (`Interaction_Sea_TanChau`) thể hiện sức mạnh phân lớp vượt trội khi thuật toán phân rã không gian dọc theo các cửa sông ven biển.
- **Tối ưu hóa biến trễ thời gian (Lag features)**: Xâm nhập mặn là quá trình tích lũy động lực học có độ trễ. Thay vì giữ lại toàn bộ chuỗi trễ (từ lag 1 đến lag 7), thuật toán thực hiện cơ chế chọn lọc nội suy ngầm. Bằng việc tận dụng các đặc trưng thống kê trượt (`mean_7d`, `std_7d`, `max_7d`), mô hình đã nắm bắt được quán tính cơ sở của dòng chảy. Nhờ đó, hệ thống chỉ giữ lại các mốc thời gian chốt chặn: `lag1, lag2` (lưu lượng nguồn tức thời) và `lag4, lag5, lag6, lag7` (thời gian lan truyền xuống vùng hạ lưu). Các mắt xích trung gian (như `lag3`) bị loại bỏ triệt để nhằm triệt tiêu hiện tượng đa cộng tuyến.
- **Phân công nhiệm vụ giữa giá trị nền và cú sốc dị thường**: Thuật toán thể hiện sự phân hóa tinh vi khi sử dụng các biến Mực nước tĩnh (`WL_lag4`, `WL_lag5`) để thiết lập ranh mặn cơ sở trong khoảng trễ 4-5 ngày. Ngược lại, tại các điểm uốn của hệ thống (ngay tại thượng lưu - lag 1, 2; và điểm cuối ra biển - lag 6, 7), các cú sốc dị thường (`Anomaly`) được ưu tiên tuyệt đối nhằm phát tín hiệu cảnh báo sớm trước các sự kiện hạn hán hoặc xả đập đột biến.

## Xây dựng mô hình và phương pháp đánh giá

### Kiến trúc: Tích hợp Cảnh báo và Dự báo

Do dữ liệu nồng độ mặn thực địa thường có tỷ trọng giá trị bằng 0 (nước ngọt) áp đảo, việc sử dụng trực tiếp các mô hình hồi quy truyền thống sẽ dẫn đến hiện tượng thiên vị lệch không. Để khắc phục, nghiên cứu đề xuất kiến trúc mô hình lai kép.

| Kiến trúc | Accuracy | Balanced Acc | MCC | $R^2$ | MAE (‰) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| XGBoost + XGBoost | 0.9341 | 0.9357 | 0.8675 | 0.7683 | 2.0748 |
| CatBoost + XGBoost | 0.9295 | 0.9287 | 0.8569 | 0.7645 | 2.0768 |
| Logistic Regression + XGBoost | 0.8205 | 0.8131 | 0.6333 | 0.7070 | 2.3821 |

*Bảng 1: Tổng hợp hiệu năng của 3 kiến trúc lai trên tập kiểm thử.*
*Nguồn: Kết quả trích xuất từ thuật toán.*

## Đánh giá và Thảo luận hiệu năng

### Phân tích định lượng năng lực hệ thống

Kết quả thực nghiệm tại Bảng 1 chỉ ra sự chênh lệch rõ rệt về năng lực giữa các cấu trúc lai, trong đó kiến trúc đồng nhất XGBoost + XGBoost thể hiện sự vượt trội toàn diện trên cả hai bài toán.

Tại bài toán Cảnh báo, bộ phân loại XGBoost đạt độ chính xác cân bằng 0.9357 và chỉ số MCC lên tới 0.8675. Mức MCC này khẳng định sự đồng thuận cực kỳ chặt chẽ giữa cảnh báo của mô hình và ranh mặn thực tế, bất chấp sự thiên lệch nặng của dữ liệu thực địa. Khả năng gác cổng xuất sắc này là tiền đề quyết định giúp bộ hồi quy XGBoost ở Bài toán 2 đạt hệ số xác định $R^2$ cao nhất (0.7683) cùng mức sai số MAE thấp nhất (2.0748). Việc chia sẻ chung một lõi thuật toán (Gradient Boosting) giữa hai bài toán giúp đặc trưng xác suất mồi ($P_{salty}$) được truyền tiếp một cách tự nhiên, tối ưu hóa triệt để quá trình Probability Stacking. Việc chủ động loại bỏ các mẫu $0\text{ ‰}$ ở Bài toán 2 cũng giúp chỉ số $R^2$ phản ánh đúng khả năng bám đỉnh mặn, thay vì bị "làm đẹp ảo" bởi lớp nước ngọt áp đảo.

Biến thể CatBoost + XGBoost bám sát ở vị trí thứ hai. Dù CatBoost có thế mạnh chống quá khớp, nhưng trên tập dữ liệu thuần số thực của nghiên cứu (chủ yếu là các chuỗi trễ và dị thường), mô hình đạt MCC 0.8569. Đáng chú ý, sự sụt giảm ở khâu phân loại đã kéo theo khâu dự báo $R^2$ giảm còn 0.7645.

Đường cơ sở Logistic Regression + XGBoost bộc lộ rõ giới hạn của các mô hình tuyến tính khi xử lý động lực học vùng cửa sông. Chỉ số MCC rơi xuống mức 0.6333 cho thấy ranh giới quyết định tuyến tính không thể nắm bắt được các tương tác phi tuyến phức tạp (như sự giằng co giữa lực đẩy triều và lưu lượng nguồn). Tuy nhiên, điểm thú vị về mặt học thuật là dù khâu gác cổng kém hiệu quả, $R^2$ tổng vẫn duy trì được mức 0.7070. Kết quả này gián tiếp khẳng định sức mạnh của kỹ thuật Phạt trọng số (Sample Weights) ở Bài toán 2: bản thân thuật toán XGBoost Regressor cực kỳ nhạy bén trong việc tự sửa sai và khớp đỉnh mặn nếu được huấn luyện độc lập trên các vùng mặn chuyên biệt.

Dựa trên các bằng chứng định lượng này, kiến trúc XGBoost + XGBoost được chính thức lựa chọn làm hệ thống cốt lõi để triển khai phân tích mô phỏng.

### Phân tích trực quan sự bám sát biến động qua từng kiến trúc

Để đánh giá chi tiết năng lực dự báo theo thời gian, sự biến thiên của nồng độ mặn thực tế so với dự báo của 3 kiến trúc trên tập kiểm thử được trình bày trực quan hóa.

#### Kiến trúc XGBoost + XGBoost

![Hình 6: Biểu đồ so sánh độ mặn thực tế và dự báo của mô hình XGBoost + XGBoost](../images/XGB_XGB_bi%E1%BB%83u%20%C4%91%E1%BB%93%20so%20s%C3%A1nh%20%C4%91%E1%BB%99%20m%E1%BA%B9n%20t%E1%BA%ADp%20test.png)
*Hình 6: Biểu đồ so sánh độ mặn thực tế và dự báo của mô hình XGBoost + XGBoost.*

Biểu đồ cho thấy sự trùng khớp ấn tượng giữa đường dự báo và thực tế. Nhờ cơ chế "gác cổng" cực kỳ chính xác của thuật toán phân loại XGBoost (Bài toán 1), vùng nước ngọt (trục hoành y=0) được bảo toàn tuyệt đối. Đường dự báo nét đứt bám chặt lấy mức 0, hầu như không xuất hiện hiện tượng rò rỉ hay cảnh báo giả (false alarms). Đặc biệt, hiện tượng trễ pha (time lag) - điểm yếu cố hữu của các mô hình thủy văn truyền thống - đã được triệt tiêu hoàn toàn. Các đỉnh mặn cực đoan (từ $35\text{ ‰}$ đến $38\text{ ‰}$) được thuật toán hồi quy XGBoost (Bài toán 2) bám sát rất sắc nét nhờ kỹ thuật Phạt trọng số (Sample Weights). Mặc dù vẫn còn một sai lệch nhỏ cục bộ (ví dụ: một đỉnh dự báo vọt lên ở khoảng mẫu số 40), nhưng về tổng thể, đây là kiến trúc sạch và đáng tin cậy nhất.

#### Kiến trúc CatBoost + XGBoost

![Hình 7: Biểu đồ so sánh độ mặn thực tế và dự báo của mô hình CatBoost + XGBoost](../images/Cat_XGB_Bi%E1%BB%83u%20%C4%91%E1%BB%93%20so%20s%C3%A1nh%20%C4%91%E1%BB%99%20m%E1%BA%B9n%20tr%C3%AAn%20t%E1%BA%ADp%20test.png)
*Hình 7: Biểu đồ so sánh độ mặn thực tế và dự báo của mô hình CatBoost + XGBoost.*

Biểu đồ của biến thể CatBoost bắt đầu bộc lộ sự thiếu nhạy bén ở màng lọc cảnh báo. Khi quan sát kỹ các vùng nước ngọt (nơi đường thực tế tiệm cận 0, ví dụ khoảng mẫu 85 hoặc 140-150), đường dự báo màu xanh liên tục xuất hiện các đỉnh vọt lên mức $10\text{ ‰} - 15\text{ ‰}$. Đây chính là hệ quả trực tiếp của việc chỉ số phân loại MCC thấp hơn: màng lọc CatBoost đã để lọt các mẫu nước ngọt qua rào chắn logic. Khi các mẫu này đi vào bộ hồi quy XGBoost (vốn chỉ được huấn luyện để bắt đỉnh mặn thực sự), nó lập tức phóng đại sai số, tạo ra các dao động giả bất thường. Sự đứt gãy này chính là nguyên nhân trực tiếp làm sụt giảm chỉ số $R^2$ của hệ thống.

#### Kiến trúc Logistic Regression + XGBoost

![Hình 8: Biểu đồ so sánh độ mặn thực tế và dự báo của mô hình Logistic Regression + XGBoost](../images/Logistic_XGB_Bi%E1%BB%83u%20%C4%91%E1%BB%93%20so%20s%C3%A1nh%20%C4%91%E1%BB%99%20m%E1%BA%B9n%20t%E1%BA%ADp%20test.png)
*Hình 8: Biểu đồ so sánh độ mặn thực tế và dự báo của mô hình Logistic Regression + XGBoost.*

Biểu đồ này phản ánh rõ rệt sự thất bại toàn diện của đường biên quyết định tuyến tính (Logistic Regression) trong vai trò gác cổng. Tại hầu hết các vùng nước ngọt an toàn, rào chắn Logistic liên tục bị xuyên thủng, sinh ra hàng loạt các "gợn sóng" và đỉnh dự báo ảo dày đặc bao phủ phần nửa dưới của biểu đồ. Tuy nhiên, điều thú vị về mặt thuật toán là ở các đỉnh mặn thực sự (khi nồng độ $> 20\text{ ‰}$), bản thân thuật toán hồi quy XGBoost lại vùng lên tự điều chỉnh rất tốt, giúp các đỉnh cao nhất vẫn được khớp ở mức độ khá. Nhờ khả năng "tự sửa sai" ở vùng mặn cao này mà chỉ số $R^2$ tổng thể vẫn giữ được ở mức 0.7070.

Dù vậy, khi xét trên bình diện an ninh nguồn nước, mọi nhiễu động giả ở vùng nước ngọt đều là điểm trừ đặc biệt nghiêm trọng vì chúng có thể kích hoạt các lệnh đóng cống ngăn mặn sai lệch, gây thiệt hại cho giao thông thủy và sinh thái. Qua sự đối chiếu trực quan này, có thể khẳng định vững chắc: XGBoost + XGBoost là kiến trúc duy nhất hội tụ đủ hai yếu tố sống còn: Sự tĩnh lặng tuyệt đối ở vùng an toàn và sự nhạy bén sắc sảo ở vùng cực đoan. Điều này minh chứng cho tính đúng đắn của việc tích hợp cơ chế Probability Stacking và Rào chắn logic trong bài toán dự báo rủi ro thiên tai.

## Thảo luận

### Ưu điểm của phương pháp tiếp cận

Chương này đã trình bày toàn diện quy trình xây dựng hệ thống dự báo xâm nhập mặn dựa trên học máy, đi từ khâu kỹ thuật đặc trưng đến kiến trúc mô hình. Sự thành công của hệ thống bắt nguồn từ hai đột phá chính:
- **Tích hợp tri thức vật lý vào đặc trưng dữ liệu**: Việc thiết lập các biến tương tác (như tỷ lệ áp lực dòng chảy và khoảng cách ra biển) cùng với các chỉ báo dị thường (Anomaly) đã giúp hệ thống máy học thấu hiểu động lực học thủy văn thay vì chỉ học vẹt các con số thuần túy.
- **Kiến trúc Hybrid phân tách rủi ro**: Thay vì ép một thuật toán hồi quy duy nhất phải xử lý tập dữ liệu có độ lệch nhiều, việc chia thành bài toán Phân loại (Cảnh báo) và Hồi quy (Dự báo) đã giải quyết triệt để hiện tượng nhiễu dự báo ở vùng nước ngọt. Sự đồng nhất sử dụng XGBoost cho cả hai bài toán giúp tối ưu hóa việc chuyển giao không gian xác suất ($P_{salty}$).

### Những hạn chế còn tồn đọng

Mặc dù đạt được hiệu năng rất cao, hệ thống hiện tại vẫn mang một số hạn chế nhất định cần được xem xét trong tương lai:
- **Phụ thuộc vào trạm kiểm soát lõi**: Mô hình phụ thuộc chặt chẽ vào độ trễ mực nước tại trạm Tân Châu. Bất kỳ sự cố đứt gãy dữ liệu kéo dài nào tại mốc thượng nguồn này cũng sẽ làm suy giảm năng lực cảnh báo của toàn bộ hệ thống hạ lưu.
- **Sự thiếu hụt dữ liệu vận hành cống**: Độ mặn thực tế tại Đồng bằng sông Cửu Long không chỉ thuận theo tự nhiên mà còn bị điều phối nhân tạo rất mạnh bởi hệ thống cống đập thủy lợi chằng chịt. Mô hình hiện tại mới chỉ học được các quy luật tự nhiên mà chưa có đầu vào số liệu đóng/mở cống thời gian thực. Điều này đôi khi dẫn đến hiện tượng mô hình dự báo có mặn (do điều kiện dòng chảy cho phép) nhưng thực tế lại đo được nước ngọt (do cống đã được đóng thủ công).
