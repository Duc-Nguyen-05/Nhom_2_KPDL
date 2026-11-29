PHẦN 1: MỞ ĐẦU

	Nguyên nhân lựa chọn đề tài
Biến đổi khí hậu và nước biển dâng đang đặt ra những thách thức nghiêm trọng đối với an ninh nguồn nước cũng như sự phát triển kinh tế - xã hội bền vững tại các vùng đồng bằng thấp ven biển. Xâm nhập mặn là một hiện tượng thủy văn phức tạp, chịu sự chi phối mạnh mẽ bởi tương quan giữa lưu lượng thượng lưu và chế độ triều cường. Trên thế giới, nhiều quốc gia đang nỗ lực phát triển các chiến lược thích ứng, điển hình là nghiên cứu về cơ chế Freshwater pushback nhằm bảo vệ các cửa sông quan trọng [1]. Song song đó, việc khai thác sức mạnh của AI đã mở ra một hướng đi mới trong công tác dự báo thủy văn. Các mô hình Deep Learning, đặc biệt là kiến trúc LSTM, đã chứng minh khả năng vượt trội trong việc nắm bắt các đặc trưng tuần hoàn và biến động dài hạn, như các nghiên cứu tại vùng đồng bằng sông Rhine–Meuse (Hà Lan) [2] hay mô hình tích hợp tại cửa sông Ma Đao Môn [3]. Sự xuất hiện của các mô hình đại diện hiệu năng cao như GeoFUSE còn giúp giảm thiểu đáng kể độ bất định trong dự báo [4].
Tại Việt Nam, khu vực Đồng bằng sông Cửu Long (ĐBSCL) đang phải đối mặt với những tác động tiêu cực nhất khi xâm nhập mặn diễn ra ngày càng sâu và khắc nghiệt, đe dọa trực tiếp tới ngành nông nghiệp và sinh kế của hàng triệu dân. Các nghiên cứu trong nước đã nhanh chóng tiếp cận xu hướng AI: Phạm Ngọc Hoài và cộng sự ứng dụng mạng ANN kết hợp với kiến trúc Random Forest để dự báo mặn trên sông Hàm Luông [5]. Tại Sóc Trăng, Nguyễn Tiến Giang và nhóm tác giả đã tích hợp LSTM với phương pháp Bayesian để tối ưu hóa dự báo tại trạm Đại Ngãi [6], trong khi một số nghiên cứu khác cũng xác nhận hiệu quả của các mô hình Machine Learning đa dạng trong việc cảnh báo ngắn hạn tại khu vực này [7], [8]. Mặc dù đã đạt được những kết quả nhất định, việc trích xuất thông tin từ các chuỗi thời gian đứt gãy và dữ liệu có tần suất hỗn hợp vẫn là một rào cản lớn, đòi hỏi các giải pháp tích hợp linh hoạt hơn.
Thách thức lớn nhất trong dự báo mặn tại ĐBSCL không chỉ nằm ở việc xây dựng mô hình mà còn ở khâu xử lý dữ liệu thực địa vốn nhiều nhiễu. Hầu hết các nghiên cứu hiện nay thường dừng lại ở các bài toán hồi quy đơn lẻ, chưa giải quyết triệt để tính chất zero-inflated của dữ liệu. Xuất phát từ thực tế đó, nghiên cứu này đề xuất giải pháp physically-informed AI với quy trình hai giai đoạn. Phương pháp này không chỉ sử dụng hệ thức vật lý Knudsen để làm sạch dữ liệu mà còn áp dụng cơ chế kết hợp giữa classification và regression, giúp tăng độ nhạy bén tại các ranh giới mặn - ngọt. Bằng cách tích hợp các đặc trưng không gian cùng biến trễ thủy văn, mô hình hướng tới việc cung cấp khả năng cảnh báo sớm ổn định ngay cả trong điều kiện dữ liệu quan trắc còn nhiều hạn chế.
Từ những lý do nêu trên, nhóm nghiên cứu thực hiện đề tài “Xây dựng các mô hình trí tuệ nhân tạo nhằm dự báo, cảnh báo nguy cơ xâm nhập mặn khu vực Đồng bằng sông Cửu Long”. Nghiên cứu kỳ vọng đóng góp một công cụ dự báo có độ chính xác cao, hỗ trợ hiệu quả cho công tác ra quyết định trong phòng chống thiên tai. Để đạt được mục tiêu này, bài viết được cấu trúc thành ba chương chính: Chương 1 tổng quan cơ sở lý thuyết và các nghiên cứu liên quan; Chương 2 tập trung xây dựng và thiết lập mô hình dự báo; Chương 3 trình bày các kết quả thực nghiệm và thảo luận chi tiết các bài học kinh nghiệm.
	Hiện trạng và tính cấp thiết của đề tài
Đồng bằng sông Cửu Long (ĐBSCL) giữ vai trò trung tâm sản xuất nông nghiệp và thủy sản trọng điểm, chiếm khoảng 56,4% sản lượng lúa gạo của cả nước theo báo cáo mới nhất [9]. Tuy nhiên, sự phát triển bền vững của vùng đang đối mặt với những thách thức chưa từng có từ biến đổi khí hậu và nước biển dâng. Với cao trình bề mặt trung bình chỉ từ 0,7 m đến 1,2 m, ĐBSCL là một trong những đồng bằng thấp nhất và dễ bị tổn thương nhất trên thế giới.
Trong những năm gần đây, xâm nhập mặn diễn ra với cường độ khốc liệt và diễn biến bất thường, đặc biệt là các đợt hạn mặn lịch sử năm 2016 và 2020. Ranh mặn 4‰ đã lấn sâu vào nội đồng gần 100 km trên các nhánh sông chính như sông Hàm Luông, sông Tiền và sông Hậu.
Nguyên nhân chính được xác định là sự kết hợp của nước biển dâng, sự suy giảm lưu lượng nước ngọt từ thượng nguồn Mekong và tác động của các hệ thống đập thủy điện [10], [11]. Tình trạng nhiễm mặn không chỉ thu hép diện tích canh tác mà còn gây suy thoái tài nguyên đất nghiêm trọng. ĐBSCL hiện là nơi sinh sống của hơn 18 triệu dân, chiếm hơn 22% dân số cả nước, đồng thời đóng góp hơn 85% lượng lúa gạo cho cả nước; do đó, biến động chất lượng nước ảnh hưởng trực tiếp đến an ninh lương thực quốc gia [9].
Nghiên cứu này xác định việc xây dựng một hệ thống dự báo thông minh, có khả năng tận dụng nguồn dữ liệu thủy văn hiện có để đưa ra cảnh báo sớm là nhiệm vụ cấp bách nhằm bảo vệ an ninh nguồn nước quốc gia.

	Mục tiêu nghiên cứu
	Mục tiêu tổng quát
Nghiên cứu thực hiện xây dựng và tối ưu hóa hệ thống mô hình trí tuệ nhân tạo đa kiến trúc nhằm dự báo chính xác nồng độ xâm nhập mặn tại các trạm thủy văn chiến lược vùng ĐBSCL. Hệ thống hướng tới hỗ trợ công tác quản lý tài nguyên nước và thích ứng với biến đổi khí hậu.
	Mục tiêu cụ thể
	Chuẩn hóa bộ dữ liệu đa nguồn: Xây dựng quy trình tiền xử lý, làm sạch và đồng bộ hóa dữ liệu từ 9 trạm mực nước trọng điểm cùng dữ liệu chất lượng nước; tập trung giải quyết các lỗi cảm biến và dữ liệu đứt gãy.
	Tích hợp tri thức vật lý vào mô hình: Triển khai hệ thức chuẩn Knudsen (S ≈ 1.806 × Cl) kế thừa từ các phân tích đặc trưng nước ven biển ĐBSCL [12], đồng thời lồng ghép các hằng số vật lý như hệ số uốn khúc của sông và vận tốc dòng chảy trung bình để tăng cường độ tin cậy.
	Phát triển kiến trúc mô hình: Xây dựng kiến trúc Hybrid XGBoost hai tầng với các nhánh Phân loại và Hồi quy tích hợp trọng số cân bằng dữ liệu nhằm tối ưu hóa dự báo trong điều kiện nhiễm mặn cực đoan.
	Đánh giá và kiểm chứng: Sử dụng các chỉ số thống kê chuẩn hóa  MAE, MCC, R2 và Balanced Accuracy để đánh giá hiệu suất dự báo của mô hình dựa trên các quy chuẩn kiểm định quốc tế [13], [14], [15].
	Đối tượng và phạm vi nghiên cứu
	Đối tượng nghiên cứu:
	Các thông số thủy văn và hóa học nước bao gồm: độ mặn, hàm lượng Chloride, mực nước và hàm lượng chất rắn lơ lửng TSS.
	Các đặc trưng vật lý ảnh hưởng đến truyền dẫn mặn: hệ số uốn khúc của sông và vận tốc dòng chảy trung bình.
	Phạm vi nghiên cứu:
	Phạm vi không gian: Nghiên cứu tập trung vào mạng lưới 9 trạm mực nước trọng điểm bao gồm: Tân Châu, Châu Đốc ở đầu nguồn; Mỹ Thuận, Cần Thơ, Chợ Lách ở vùng giữa; Phụng Hiệp, Vị Thanh ở vùng nội đồng. Các trạm biên vùng thượng nguồn như Giang Sơn và Đức Xuyên cũng được đưa vào để nắm bắt động lực dòng chảy khu vực. Dữ liệu chất lượng nước được thu thập rải rác tại các khu vực này để phục vụ mô hình hóa.
	Phạm vi nội dung: Tập trung vào diễn biến xâm nhập mặn trong các tháng đỉnh điểm mùa khô, gồm tháng 3, tháng 4, tháng 5 và tháng 6.
	Phạm vi thời gian: Dữ liệu lịch sử được khai thác trong giai đoạn từ năm 2016 đến năm 2022; nghiên cứu loại trừ năm 2018 do biến động dữ liệu.
	Phương pháp nghiên cứu
Để thực hiện đề tài này, nhóm nghiên cứu áp dụng các phương pháp thực nghiệm chính sau:
	Phương pháp thu thập và xử lý số liệu: Thu thập và tổng hợp dữ liệu thủy văn từ nhiều nguồn khác nhau để xây dựng cơ sở lý luận và minh chứng cho các luận điểm nghiên cứu.
	Phương pháp nghiên cứu định lượng: Đo lường và tổng hợp các kết quả, tính toán các chỉ số thống kê sai số để kiểm định và đưa ra kết luận khoa học.
	Phương pháp thực nghiệm: Triển khai các cuộc thực nghiệm xây dựng mô hình Hybrid XGBoost với bộ dữ liệu thực tế để kiểm tra các giả định nghiên cứu.
	Phương pháp phân tích tổng kết kinh nghiệm: Tổng hợp từ các thành quả nghiên cứu dự báo mặn trước đó để làm nền tảng cho hướng đi hiện tại.
	Phương pháp quan sát: Phân tích hoạt động của người dùng trên các hệ thống dự báo hiện hành nhằm xác định các vấn đề tồn đọng để cải thiện hệ thống.
	Phương pháp phân tích và tổng hợp: Nghiên cứu và tóm tắt thông tin từ đa nguồn để đưa ra các nhận định có giá trị thực tiễn.
	Tổng quan tình hình nghiên cứu
	Tình hình nghiên cứu quốc tế
Trên bình diện quốc tế, xu hướng thay thế các mô hình vật lý phức tạp bằng các mô hình dự báo thay thế sử dụng trí tuệ nhân tạo đang phát triển mạnh mẽ. Các nghiên cứu tại cửa sông Ma Đao Môn áp dụng thành công các kiến trúc học sâu tích hợp như LSTM-GRU-CNN, chứng minh khả năng vượt trội trong việc xử lý dữ liệu đa nguồn [3], [16]. Ngoài ra, kiến trúc Dual-stream LSTM tại đồng bằng sông Rhine–Meuse giúp tách biệt hiệu quả các tác động của hóa môi trường và thủy động lực học. Phương pháp này rút ngắn hàng nghìn lần thời gian tính toán so với các mô hình vật lý truyền thống [2].
Xu hướng hiện nay tập trung vào các toán tử nơ-ron như GeoFUSE và các kỹ thuật đồng hóa dữ liệu để tinh chỉnh mô hình bằng dữ liệu IoT thời gian thực, giúp giảm thiểu độ bất định trong dự báo dài hạn [4]. Các nghiên cứu gần đây cũng nhấn mạnh sự cần thiết của việc phân tích độ trễ của lưu lượng và biên độ triều để tối ưu hóa cửa sổ dự báo [3], [1].
	Tình hình nghiên cứu tại Việt Nam
Tại Việt Nam, nhiều chuyên gia đạt được những thành tựu quan trọng trong việc ứng dụng học máy vào bài toán xâm nhập mặn. Phạm Ngọc Hoài và cộng sự (2022) chứng minh mạng nơ-ron nhân tạo đạt hiệu quả cao trên sông Hàm Luông so với các phương pháp hồi quy truyền thống [5].
Tại Sóc Trăng, Nguyễn Tiến Giang (2023) áp dụng thành công LSTM kết hợp tối ưu hóa Bayesian để tìm ra bộ siêu tham số lý tưởng tại trạm Đại Ngãi, duy trì độ chính xác ngay cả khi dự báo đa bước [6].
Các nghiên cứu của Đặng Lệ Thị Thanh và Nguyễn Đức Phong cũng khẳng định sức mạnh của các thuật toán như RFR, SVR và XGBoost trong việc cảnh báo mặn ngắn hạn tại các vùng chịu ảnh hưởng triều mạnh [7], [8]. Sự khác biệt về bản chất xâm nhập giữa các vùng thượng lưu và hạ lưu đã được định lượng rõ nét, làm cơ sở thực tiễn cho việc thiết lập các mô hình dự báo chuyên biệt [17], [8].

 
PHẦN 2: NỘI DUNG VÀ KẾT QUẢ NGHIÊN CỨU

CHƯƠNG 1: CƠ SỞ LÍ THUYẾT
	Cơ sở lý thuyết và phương pháp luận
	Động lực học sông ngòi và lan truyền thủy triều
Quá trình xâm nhập mặn tại vùng ĐBSCL là kết quả của sự tương tác phức tạp giữa hai hệ thống lực đối nghịch: lực đẩy từ biển và lực cản từ lục địa. Thuyết lan truyền thủy triều xác định rằng chế độ bán nhật triều không đều từ biển Đông và nhật triều từ biển Tây đóng vai trò là động lực chính mang khối nước mặn vào sâu trong đất liền [17].
Biên độ triều đóng vai trò quyết định; trong đó các kỳ triều cường vào ngày rằm và mùng một âm lịch hàng tháng thường ghi nhận ranh mặn lấn sâu nhất. Hiện tượng này xảy ra do áp lực triều đạt giá trị cực đại trong các chu kỳ thiên văn định kỳ.
Ngược lại, lưu lượng nước ngọt từ thượng nguồn, gồm sông Tiền và sông Hậu, đóng vai trò là lực đẩy ngược, ngăn chặn sự xâm nhập của nước mặn. Theo nguyên lý độ trễ thời gian, biến động mực nước tại các trạm đầu nguồn như Tân Châu và Châu Đốc không tác động ngay lập tức mà có độ trễ nhất định khi lan truyền xuống hạ lưu [11], [8].
Đối với các trạm khu vực giữa lưu vực như Cần Thơ hay Vĩnh Long, độ trễ thường kéo dài từ một đến ba ngày. Trong khi đó, tại các khu vực ven biển như Sóc Trăng hay Bến Tre, tác động của lưu lượng thượng nguồn có thể trễ từ năm đến bảy ngày. Việc định lượng chính xác các khoảng trễ này là cơ sở cốt lõi để mô hình học máy nhận diện các tín hiệu cảnh báo sớm dựa trên dữ liệu thượng nguồn.
Ngoài ra, hình thái uốn khúc của hệ thống kênh rạch khiến khoảng cách lan truyền thực tế dài hơn đáng kể so với khoảng cách địa lý tuyến tính. Việc đánh giá chính xác khoảng cách dòng chảy thực tế thông qua hệ số uốn khúc sông giúp hệ thống định giá đúng mức độ pha loãng của nồng độ mặn trên đường truyền.
	Cơ sở hóa học thủy vực và kỹ thuật điền khuyết số liệu
Do đặc thù của mạng lưới quan trắc thủy văn thường xuyên đối mặt với các lỗi cảm biến, gián đoạn truyền tin hoặc hư hỏng thiết bị, nghiên cứu yêu cầu xây dựng các thuật toán điền khuyết số liệu có tính khoa học để đảm bảo tính toàn vẹn của chuỗi dữ liệu đầu vào.

	Quy tắc bảo toàn pha trộn và hệ thức Knudsen 
Trong vật lý hải dương và hóa học thủy vực, nồng độ các ion chính trong nước lợ tại vùng cửa sông tuân theo nguyên lý bảo toàn tỷ lệ. Sự biến động nồng độ mặn hoàn toàn phụ thuộc vào tỉ lệ hòa trộn vật lý giữa khối nước biển và nước ngọt. Hệ thuật Knudsen xác định mối tương quan tuyến tính chặt cụ thể giữa độ mặn tổng số (S, đơn vị ‰) và hàm lượng ion Clorua (Cl−, đơn vị ‰) theo tiêu chuẩn Bảng Thủy văn Quốc tế kế thừa qua các nghiên cứu đặc trưng tại ĐBSCL [12]:
S(‰) = 1.80655 × Cl(‰) (1 - 1)
Hệ thức Knudsen đóng vai trò là bộ lọc kiểm chứng vật lý tinh vi. Hệ thống đối soát tự động giá trị đo từ hai cảm biến độc lập; nếu tỷ lệ S/Cl chênh lệch quá mức cho phép, bộ lọc sẽ loại bỏ dữ liệu nhiễu. Đồng thời, nghiên cứu áp dụng kỹ thuật nội suy chéo để sử dụng hàm lượng Clorua phục hồi độ mặn, nhằm tối ưu hóa lượng thông tin hiện có [5], [12].
	Thuật toán so khớp đặc trưng ngẫu nhiên 
Đối với các đợt đứt gãy số liệu dài ngày từ các trạm mực nước biên, mô hình áp dụng phương pháp So khớp đặc trưng thay vì lấy giá trị trung bình đơn thuần nhằm bảo toàn phương sai tự nhiên. Khoảng cách tương đồng d giữa thời điểm khuyết dòng và các thời điểm lịch sử được tính toán trên không gian đa chiề
d(x_i,x_j )= √(∑_(k=1)^n▒(x_ik-x_jk )^2 )  (1-2)
Áp dụng nguyên lý của thuật toán So khớp Trung bình Dự đoán, hệ thống tìm ra năm ứng viên lịch sử có độ tương đồng cao nhất và tiến hành chọn mẫu ngẫu nhiên để điền khuyết [18]. Phương pháp này duy trì được hình dáng phân phối xác suất của số liệu thực địa, đảm bảo dữ liệu phục hồi không bị làm phẳng mà mang đầy đủ tính biến thiên của dòng chảy tự nhiên [5].
	Kỹ thuật trích xuất đặc trưng không gian và thời gian
Để nâng cao khả năng học của hệ thống, nghiên cứu mã hóa tri thức cơ sở về thời gian theo không gian tuần hoàn. Kỹ thuật mã hóa vòng tròn chuyển đổi số ngày trong năm (t, từ 1 đến 365) thành các tọa độ trên đường tròn đơn vị thông qua các hàm lượng giác:
〖Day〗_sin= sin((2π⋅t)/(365 ))   (1-3)
〖Day〗_cos= cos((2π⋅t)/(365 ))   (1-4)
Kỹ thuật này giúp mô hình nhận diện được tính mùa vụ trơn tru, thay vì coi ngày đầu năm và ngày cuối năm là hai khoảng cách rời rạc trên trục thời gian [6], [19]. Ngoài ra, nghiên cứu tính toán các biến động dị thường bằng cách loại bỏ giá trị quy luật lịch sử trung bình thường kỳ:
Anomaly = 〖Value〗_current- 〖Mean〗_(historical_daily )   (1-5)
Phương pháp triệt tiêu đường nền này giúp lọc bỏ các hiện tượng thay đổi theo mùa dập khuôn. Trí tuệ nhân tạo sẽ tập trung hoàn toàn vào các tín hiệu cảnh báo cực đoan do tác động của đợt hạn mặn nghiêm trọng hay sự vận hành bất thường của hồ chứa thượng nguồn [20], [1].
	Kiến trúc mô hình máy học lai hai giai đoạn
Dữ liệu nồng độ mặn tại các trạm nội đồng mang bản chất phân bố bùng nổ điểm không, do mạng lưới sông ngòi phần lớn thời gian trong năm hoàn toàn là nước ngọt. Các mô hình hồi quy truyền thống thường thất bại trong việc học định lượng đa số điểm dữ liệu không có mặn, gây ra sai số hệ thống tích lũy [16].
Báo cáo đề xuất ứng dụng kiến trúc thuật toán lai hai giai đoạn:
	Giai đoạn phân lớp nhận diện: Đóng vai trò lớp rào chắn cảnh báo. Bộ phân loại nhị phân thực hiện định hướng tập dữ liệu để xác định xác suất xảy ra xâm nhập mặn P (S ≥ 0.2).
	Giai đoạn hồi quy cường độ: Đảm nhiệm chức năng tính toán giá trị nồng độ cụ thể E[S | S ≥ 0.2] dựa trên các lát cắt không gian mà giai đoạn phân lớp đã chỉ định.
Nhằm hóa giải tình trạng mất cân bằng dữ liệu, nghiên cứu áp dụng tỷ lệ trọng số bù trừ động trong quá trình huấn luyện. Việc ép hệ số trọng tài nghịch đảo giúp thuật toán phân lớp nhạy bén hơn, tránh bỏ sót các đợt mặn hiếm gặp [5]. Sản phẩm đầu ra dự báo cuối là sự tích hợp theo chuỗi xác suất Markov:
Prediction = P (S ≥ 0.2) × E[S | S ≥ 0.2]  (1 - 6)
 
 
	Nguyên lý tối ưu hóa trong thuật toán XGBoost
Hệ thống tính toán nền tảng dựa trên XGBoost, tối đa hóa mục tiêu thông qua kiểm soát quá khớp tinh gọn:
L(ϕ)=∑_i▒l(y ̂_i,y_i ) +∑_k▒〖Ω(f_k )   (1-7)〗
Với Ω(f)=γ T+1/2 λ ‖w‖^2 là thành phần chính quy hóa giúp ràng buộc số lượng và độ sâu của các mạng lưới cây định danh.
Thuật toán sử dụng phép khai triển chuỗi Taylor bậc hai để xấp xỉ hàm thiệt hại rủi ro. Bằng cách sử dụng dòng thông tin độ cong ma trận Hessian, hệ thống tính toán kết quả độ lợi phân nhánh phục vụ việc xây dựng từng nhánh mạng lưới quyết định [23]:
Gain=1/2 [(G_L^2)/(H_L+λ)+(G_R^2)/(H_R+λ)-(G_L+G_R )^2/(H_L+H_R+λ)]-γ  (1-8) 
 
Đặc biệt, cơ cấu nhận biết dữ liệu thưa thớt tự nhiên của XGBoost giúp hệ thống phản ứng nhanh nhạy và chịu lỗi tốt. Khi cây quyết định chạm tới một điểm dữ liệu không xác định, hệ thống tự động gán phân dòng này vào hướng mặc định tối ưu độ lợi tốt nhất [21].
	Cơ sở toán học của hệ thống chỉ số đánh giá và kiểm chứng
Nghiên cứu thiết lập quy chuẩn kiểm định thông qua hệ thống gồm bốn trụ cột đánh giá chuyên sâu nhằm định lượng chuẩn xác hiệu năng dự báo. Các chỉ số này phản ánh trực tiếp ranh giới an toàn trong quản trị tài nguyên nước.

	Chỉ số đánh giá năng lực hồi quy cường độ mặn
	Hệ số xác định (R2): Đo lường tỷ lệ phương sai của giá trị nồng độ mặn được giải thích bởi sự kết hợp của các đặc trưng đầu vào động lực học:
R^2=1-(∑_(i=1)^n▒(y_i-y ̂_i )^2 )/(∑_(i=1)^n▒(y_i-y ̅_i )^2 )   (1-9)
	Sai số tuyệt đối trung bình (MAE): Đo lường khoảng cách tuyệt đối trung bình giữa giá trị dự báo và thực đo theo hàm lượng phần nghìn (‰):
MAE=1/n ∑_(i=1)^n▒|y_i- y ̂_i |    (1-10) 
 
1.6.6.2.       Chỉ số độ ổn định trong nhận diện cảnh báo sớm 
Tác giả sử dụng ma trận nhầm lẫn và diện tích dưới đường cong ROC để kiểm soát tính chính xác của hệ thống khi xác nhận ngưỡng ranh mặn chuẩn (≥ 0.2‰). Việc triệt bỏ tỷ lệ bỏ lọt rủi ro là ưu tiên hàng đầu trong công tác cảnh báo sớm.

	Chỉ số chuyên sâu cho dữ liệu bùng nổ điểm không 
Do hiện tượng bùng nổ điểm không, nghiên cứu bổ sung độ chính xác cân bằng, chỉ số Cohen’s Kappa và hệ số tương quan Matthews để đánh giá thực chất sức mạnh mô hình. MCC đóng vai trò là tuyến phòng ngự thống kê cao nhất, chỉ đạt giá trị tối ưu khi hệ thống biểu hiện xuất sắc đồng đều trên mọi phân vùng của ma trận nhầm lẫn.

1.6.6.4.       Cơ chế phân lập phần dư và xử lý giới hạn sai số cực đoan 
Thuật toán phân lập các phân tử cực trị sai số lớn nhất giúp nhận diện các hiện tượng “Thiên nga đen” – những sự kiện nhiễm mặn đột biến do chuỗi đập thủy điện vận hành ngắt quãng hoặc tác động từ quy luật El Nino bất thường. Kết quả phân tích này cung cấp chìa khóa để xác định giới hạn tin cậy cho mọi kịch bản rủi ro ngoài tập huấn.
 
 

CHƯƠNG 2: XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ KẾT QUẢ DỰ BÁO
Chương này trình bày quy trình chuyển hóa dữ liệu thô hiện trường thành tập dữ liệu chuẩn hóa phục vụ phân tích. Trọng tâm là sự kết hợp giữa quy luật thủy văn và thuật toán học máy để khôi phục các giá trị khuyết thiếu một cách khách quan, từ đó thiết lập hệ thống dự báo chuyên biệt tối ưu hóa nồng độ mặn theo các ràng buộc vật lý thực tế.
2.1. Nghiên cứu và xử lý dữ liệu
	Làm sạch và khôi phục dữ liệu
Dữ liệu quan trắc tại các trạm thường chứa sai sót từ thiết bị hoặc lỗi nhập liệu. Tác giả thực hiện quy trình chuẩn hóa gồm: ép kiểu số thực cho các trường định lượng (tọa độ, nồng độ mặn, nồng độ Chloride, TSS), xử lý ký tự lạ thành giá trị khuyết (NaN) và đồng bộ định dạng thời gian (datetime) để trích xuất đặc tính mùa vụ.
Nghiên cứu áp dụng kiểm tra chéo vật lý giữa nồng độ mặn (S) và Chloride (Cl−) để loại bỏ nhiễu cảm biến:
(S > 0 ∧ Cl− = 0) ∨ (Cl− > 0 ∧ S = 0) ⇒ {S, Cl−} → NaN (2 - 1)
Quy trình khôi phục dữ liệu ưu tiên tri thức thủy văn:
	Nội suy chéo vật lý: Nếu khuyết một trong hai biến S hoặc Cl, giá trị còn lại được tính qua hệ thức Knudsen [12]: S = 1, 80665 × Cl.
	Nội suy tuyến tính: Áp dụng cho các khoảng khuyết ngắn trong ngày (tối đa 3 ngày). Các ô trống biên được xử lý bằng phương pháp điền tiến và điền lùi.
	Điền khuyết bằng Stochastic PMM-KNN: Đối với mực nước, nghiên cứu sử dụng thuật toán so khớp trung bình dự đoán ngẫu nhiên (PMM) [18] kết hợp K-láng giềng gần nhất (KNN) [22]. Phương pháp này giúp bảo toàn biến động tự nhiên thay vì làm phẳng dữ liệu như nội suy truyền thống.

Hình 1: So khớp mật độ (KDE) của mực nước trước và sau khi khôi phục.
Nguồn: Tác giả tự thực hiện từ dữ liệu thực nghiệm.



Dựa trên kết quả trực quan hóa tại Hình 1, nghiên cứu rút ra các đánh giá về hiệu quả của thuật toán:
	Tính tương đồng về phân phối: Hàm mật độ sau khi điền khuyết (vùng đỏ) bám sát dữ liệu gốc (đường xanh). Thuật toán nắm bắt tốt đặc trưng thủy văn từ các trạm thượng nguồn đến các vùng hạ lưu chịu ảnh hưởng triều cường.
	Bảo toàn xu hướng chung: Phạm vi cực trị và vị trí các đỉnh mật độ chính hoàn toàn nhất quán với dữ liệu gốc, đảm bảo không làm lệch xu hướng vận động tự nhiên của dòng chảy.
	Tái tạo cấu trúc đa đỉnh: Mô hình duy trì tốt các đỉnh phụ tại trạm Giang Sơn và Đức Xuyên. Cơ chế chọn mẫu ngẫu nhiên giúp tránh hiện tượng hội tụ về giá trị trung bình, bảo toàn tính chân thực cho bộ dữ liệu huấn luyện.
	Đồng bộ hóa và phân tích đặc trưng
Để đảm bảo tính khách quan, dữ liệu 9 trạm được hợp nhất theo bộ lọc nghiêm ngặt, chỉ giữ lại những ngày đầy đủ thông tin tại tất cả các trạm chủ chốt. Nghiên cứu sử dụng hệ số Spearman (ρ) để phân tích mối quan hệ phi tuyến giữa các tiểu vùng thủy văn (Hình 2.2).
 
Hình 2: Ma trận tương quan Spearman nồng độ mặn giữa các trạm.
Nguồn: Kết quả phân tích từ bộ dữ liệu thực nghiệm.
Kết quả cho thấy hệ thống sông Tiền và sông Hậu có sự liên kết rất mạnh (ρ > 0, 90), trong khi nhóm trạm vùng cao (Giang Sơn) thể hiện sự độc lập về động lực học. Tầm quan trọng của trạm Tân Châu được khẳng định qua tương quan cao (0, 6 ∼ 0, 8) với nồng độ mặn hạ lưu.
Phân tích các yếu tố quyết định mặn Hình 3 chỉ ra rằng vĩ độ và khoảng cách tới biển là các đặc trưng địa lý quan trọng nhất. Biến động nồng độ mặn không chỉ phụ thuộc vào trạng thái tức thời mà còn mang tính tích lũy thông qua các biến trễ thời gian (lag 1-5 ngày).
 
Hình 3: Đặc trưng tương quan cao (trái) và thấp (phải) với nồng độ mặn.
Nguồn: Kết quả trích xuất từ bộ dữ liệu tổng hợp.
	Vĩ độ và khoảng cách tới biển đứng đầu danh sách tương quan (ρ > 0, 35). Kết quả này minh chứng thực nghiệm cho quy luật: xâm nhập mặn diễn ra theo trục Bắc-Nam và cường độ giảm dần khi đi sâu vào đất liền.
	Lưu lượng Tân Châu và các biến trễ (lag1) giữ vị trí then chốt, xác nhận dòng chảy nước ngọt là lực đẩy đối kháng trực tiếp ngăn chặn mặn lấn sâu.
	Sự xuất hiện của các biến trễ từ 1 đến 5 ngày chỉ ra rằng nồng độ mặn là kết quả của quá trình tích lũy động lực học thay vì chỉ biến đổi tức thời.

	Nhóm đặc trưng có ảnh hưởng thấp
Các biến có tương quan thấp (ρ < 0, 03) tại Hình 4 cung cấp những góc nhìn quan trọng về kiểm soát nhiễu:
 

 
Hình 4: Nhóm đặc trưng có tương quan thấp nhất với nồng độ mặn.
Nguồn: Kết quả phân tích độ quan trọng của đặc trưng.
	Các yếu tố thời gian thuần túy (tháng, ngày trong năm) có tương quan rất thấp. Điều này cho thấy tính mùa vụ của xâm nhập mặn thực chất được thể hiện gián tiếp qua biến động nồng độ TSS và mực nước.
	Các biến trễ xa từ các vùng địa hình cao không còn giữ được ảnh hưởng tới nồng độ mặn hiện tại, xác định giới hạn về độ trễ thời gian của hệ thống.
	Kinh độ ít ảnh hưởng hơn vĩ độ, tái khẳng định xâm nhập mặn chủ yếu diễn ra theo hướng dọc các cửa sông chính thay vì biến động theo phương ngang giữa các lưu vực.
	Phân vùng địa lý và chuẩn hóa sai biệt
Để nâng cao khả năng học của mô hình đối với các kịch bản cực đoan, nghiên cứu thực hiện kỹ thuật phân vùng dữ liệu và chuẩn hóa sai biệt (Anomaly Detection).

	Phân vùng địa lý thủy văn 
Dựa trên tọa độ trạm và đặc tính dòng chảy, nghiên cứu chia dữ liệu thành hai vùng chiến lược (Hình 5):
 

 
Hình 5: Bản đồ phân vùng khu vực nghiên cứu: Bán đảo Cà Mau và Hệ thống sông Tiền/Hậu.
Nguồn: Xây dựng dựa trên tọa độ địa lý các trạm quan trắc.
	Vùng 1 (Bán đảo Cà Mau): Gồm các trạm chịu ảnh hưởng kép từ biển Đông và biển Tây. Khu vực này có mạng lưới kênh rạch chằng chịt và ít nhận được xung lực trực tiếp từ dòng chính Mekong.
	Vùng 2 (Hệ thống sông Tiền và sông Hậu): Gồm các trạm nằm trong hành lang dòng chảy chính, chịu sự chi phối mạnh mẽ của lưu lượng thượng nguồn và thủy triều biển Đông.

	Chuẩn hóa sai biệt
Nghiên cứu áp dụng kỹ thuật chuẩn hóa sai biệt nhằm lọc bỏ nhiễu mùa vụ lặp đi lặp lại:
	Mực nước: Tính toán hiệu số giữa giá trị quan sát và mức trung bình lịch sử của ngày tương ứng trong năm. Việc loại bỏ giá trị nền giúp mô hình tập trung nhận diện các trạng thái bất thường như triều cường hoặc hạn hán [19].
 
	Chất rắn lơ lửng: Nồng độ TSS được chuẩn hóa theo cơ chế phân tầng, trừ đi giá trị trung bình theo từng tháng và từng vùng địa lý. Cách tiếp cận này giúp khử đi sự khác biệt về nền trầm tích tự nhiên, làm nổi bật các biến động chất lượng nước do tác động ngoại cảnh.
	Xây dựng mô hình và phương pháp đánh giá
	Kiến trúc mô hình máy học hai giai đoạn
Do dữ liệu nồng độ mặn thực địa thường có tỷ trọng giá trị bằng 0 (nước ngọt) áp đảo, nghiên cứu đề xuất kiến trúc hai giai đoạn nhằm tách biệt nhiệm vụ nhận diện trạng thái và dự báo định lượng.
	Giai đoạn 1: Bộ phân loại trạng thái (XGBClassifier)
Tầng này thực hiện xác định xác suất xảy ra xâm nhập mặn với ngưỡng cơ sở τ = 0, 2 ‰.
	Xử lý mất cân bằng lớp: Sử dụng trọng số động dựa trên tỷ lệ mẫu mặn/ngọt để tăng cường độ dốc lỗi cho lớp thiểu số, buộc mô hình phải học kỹ các đặc trưng của các đợt xâm nhập mặn hiếm gặp.
	Màng lọc tin cậy: Thiết lập ngưỡng xác suất 0,65 thay vì 0,5 để đảm bảo tính ổn định, chỉ những tín hiệu mặn rõ nét mới được chuyển tiếp sang tầng dự báo nồng độ.
	Giai đoạn 2: Bộ hồi quy nồng độ (XGBRegressor)
Dự báo giá trị nồng độ mặn thực tế [21] cho các mẫu đã qua màng lọc của Giai đoạn 1. Bộ hồi quy này chỉ được huấn luyện trên tập dữ liệu đã có dấu hiệu mặn, giúp tối ưu hóa tài nguyên tính toán vào việc giảm thiểu sai số tại các đỉnh mặn thay vì bị làm mượt bởi dữ liệu nước ngọt.
	Quy trình huấn luyện và tối ưu hóa
Nghiên cứu áp dụng phương pháp phân tách dữ liệu đa tầng với tỷ lệ 70 : 15 : 15 (Huấn luyện - Kiểm chứng - Kiểm thử). Cơ chế dừng sớm (Early Stopping) [23] được thiết lập ở 50 vòng lặp để ngăn chặn hiện tượng quá khớp và bảo toàn khả năng tổng quát hóa của mô hình trên dữ liệu mới.
Kết quả dự báo cuối cùng là sự tích hợp theo điều kiện xác suất:
y ̂_final=I(P_salty>0,65)×y ̂_reg  (2 - 2)
	Hệ thống chỉ số đánh giá
Hiệu năng mô hình được kiểm chứng qua hệ thống chỉ số đa chiều:
	Hồi quy: Hệ số xác định R2 và Sai số tuyệt đối trung bình (MAE) [13].
	Phân loại: Độ chính xác cân bằng (Balanced Accuracy) [14] và Hệ số tương quan Matthews (MCC) [15] dành cho dữ liệu mất cân bằng.
	Phân lập phần dư: Nhận diện các kịch bản dự báo sai lệch lớn nhất để xác định giới hạn tin cậy của hệ thống trước các hiện tượng thủy văn dị thường.

	Giới thiệu thực nghiệm
Chương này đánh giá hiệu năng của kiến trúc XGBoost hai giai đoạn trong dự báo độ mặn tại Đồng bằng sông Cửu Long. Nghiên cứu tập trung vào khả năng nhận diện trạng thái mặn – ngọt và tính toán nồng độ thực tế dưới tác động của các yếu tố thủy văn dị thường.
Tập dữ liệu gồm 2.196 mẫu quan trắc được phân chia theo tỷ lệ 70 : 15 : 15. Đặc trưng đầu vào bao gồm tọa độ địa lý, khoảng cách tới biển, các biến thời gian mã hóa vòng lặp, cùng các giá trị dị thường mực nước và lưu lượng tại các trạm biên chủ chốt. Kết quả thống kê sơ bộ ở Bảng 1 cho thấy nồng độ mặn cực đại tại Cà Mau (R1) đạt tới 39,4 ‰, trong khi hệ thống sông Tiền/Hậu (R2) chịu ảnh hưởng ngọt hóa mạnh với giá trị trung bình chỉ 0,94 ‰.

Bảng 1: Thống kê mô tả nồng độ mặn tại vùng R1 và R2
Thông số	Bán đảo Cà Mau (R1)	Hệ thống sông Tiền/Hậu (R2)
Số lượng mẫu	1.507	689
Trung bình (‰)	6,38	0,94
Cực đại (‰)	39,40	19,80
Nguồn: Tác giả tự thực hiện.


	Đánh giá hiệu năng toàn diện
	Năng lực phân loại trạng thái mặn
Bộ phân loại XGBoost được huấn luyện với màng lọc xác suất 0,65. Để đánh giá tính khách quan trên dữ liệu, nghiên cứu sử dụng các chỉ số phù hợp với bài toán phân loại nhị phân.
Tại Bán đảo Cà Mau (R1), mô hình đạt độ chính xác cân bằng 0,8808 và chỉ số tương quan Matthews (MCC) là 0,7621 [15]. Hệ số Kappa đạt 0,7545, nằm trong dải thỏa thuận đáng kể theo thang đo chuyên dụng [24]. Tại hệ thống sông Tiền/Hậu (R2), mô hình duy trì MCC 0,6835 và độ chính xác cân bằng 0,8441 [14]. Những kết quả này khẳng định tầng màng lọc hoạt động ổn định, bảo đảm cung cấp các mẫu thử chất lượng cho tầng hồi quy tiếp theo.
	Độ chính xác dự báo nồng độ định lượng
Sau khi vượt qua màng lọc, nồng độ mặn được ước tính qua bộ hồi quy XGBoost [21]. Kết quả tại Bảng 2 cho thấy giá trị R2 đạt từ 0,73 đến 0,76. MAE tại R1 (2,4 ‰) tuy cao hơn R2 (0,34 ‰) nhưng phản ánh đúng biến động thực tế của từng khu vực.
Bảng 2: Tổng hợp hiệu năng mô hình XGBoost hai giai đoạn
Vùng	R2 [13]	MAE [13]	Balanced Acc [14]	MCC [15]	Kappa [24]
Cà Mau (R1)	0,7310	2,4035	0,8808	0,7621	0,7545
Sông Tiền/Hậu (R2)	0,7624	0,3393	0,8441	0,6835	0,6829
Nguồn: Kết quả phân tích từ dữ liệu thực nghiệm.
Việc tách biệt nhiệm vụ nhận diện trạng thái giúp triệt tiêu hiện tượng mô hình bị phản ứng chậm trước các biến động mặn đầu mùa, vốn là thách thức khi áp dụng hồi quy trực tiếp trên dữ liệu thủy văn hỗn hợp mặn – ngọt.
	Phân tích trực quan và thảo luận
	Khả năng bám sát biến động nồng độ


Hình 6 trình bày sự trùng khớp giữa giá trị dự báo và thực tế trên tập kiểm thử.
 
Hình 6: So sánh nồng độ mặn dự báo và thực tế trên tập kiểm thử
Nguồn: Tác giả tự thực hiện.
Một ưu điểm quan trọng là mô hình không xuất hiện hiện tượng trễ pha thời gian. Các đỉnh mặn dự báo trùng khớp về thời điểm với giá trị thực tế, chứng minh việc tích hợp các đặc trưng mực nước trễ đã giúp XGBoost nắm bắt kịp thời các xung lực triều. Tuy nhiên, tại R1, mô hình có xu hướng bị làm mượt nhẹ tại các vùng nồng độ thay đổi quá nhanh.
	Đánh giá độ tin cậy của bộ phân loại
Ma trận nhầm lẫn ở Hình 7 và đường cong ROC ở Hình 8 minh chứng cho hiệu quả của tầng nhận diện. AUC đạt 0,9691 tại R1 và 0,9251 tại R2, khẳng định khả năng tách biệt lớp rất mạnh mẽ.
 

 
Hình 7: Ma trận nhầm lẫn của bộ phân loại XGBoost
Nguồn: Tác giả tự thực hiện.

Hình 8: Đường cong ROC-AUC đánh giá hiệu năng phân loại
Nguồn: Tác giả tự thực hiện.
Việc duy trì số lượng mẫu dương tính giả cực thấp, dưới 7 mẫu, là yếu tố sống còn giúp hệ thống vận hành tin cậy, tránh các báo động mặn sai cho công tác quản lý nước.
	Thảo luận về kiến trúc mô hình
Kiến trúc hai giai đoạn giúp mô hình hóa đúng bản chất vật lý của xâm nhập mặn:
	Xử lý nhiễu mặn nền: Tầng phân loại loại bỏ các sai số tích lũy tại vùng nước ngọt, giúp bộ hồi quy tập trung vào các dải nồng độ thực tế.
	Cơ chế bắt đỉnh mặn: Nhờ màng lọc xác suất, mô hình tránh được hiện tượng bị làm mượt kết quả bởi lớp đa số các mẫu ngọt, từ đó phản ứng nhạy bén hơn với các đỉnh mặn.
Dù vậy, hệ thống vẫn chịu ảnh hưởng bởi chất lượng dữ liệu mực nước và tính phức tạp của hệ thống cống ngăn mặn tại khu vực Cà Mau. Đây là các yếu tố cần được tính đến trong các nghiên cứu mở rộng trong tương lai.
	Tóm tắt chương
Chương 2 kết luận rằng mô hình XGBoost hai giai đoạn đạt hiệu năng dự báo ổn định với khả năng bắt đỉnh mặn nhạy bén. Sự kết hợp giữa màng lọc xác suất và các đặc trưng thủy văn dị thường đã cung cấp một công cụ dự báo mạnh mẽ, bảo đảm tính thực tiễn trong công tác cảnh báo xâm nhập mặn tại Đồng bằng sông Cửu Long.
 

PHẦN 3: KẾT LUẬN VÀ KIẾN NGHỊ
Đề tài đã tập trung nghiên cứu và xây dựng mô hình trí tuệ nhân tạo phục vụ dự báo, cảnh báo nguy cơ xâm nhập mặn tại khu vực Đồng bằng sông Cửu Long trên cơ sở dữ liệu thủy văn và độ mặn thực đo. Xuất phát từ đặc trưng dữ liệu thực tế gồm tính phi tuyến mạnh, mất cân bằng giữa trạng thái nước ngọt và nước mặn, cùng sự xuất hiện thưa của các đỉnh mặn lớn, nghiên cứu đã lựa chọn hướng tiếp cận mô hình học máy theo pipeline hai giai đoạn nhằm nâng cao cả độ chính xác dự báo lẫn khả năng ứng dụng trong thực tiễn vận hành.
Về mặt phương pháp, đề tài đã thực hiện các nội dung chính gồm: (i) khảo cứu cơ sở lý thuyết và tổng quan các nghiên cứu liên quan đến dự báo xâm nhập mặn trong và ngoài nước; (ii) phân tích, tiền xử lý và tổ chức lại bộ dữ liệu theo không gian và thời gian để phản ánh đúng đặc trưng thủy động lực của từng vùng; (iii) xây dựng mô hình XGBoost hai giai đoạn, trong đó giai đoạn đầu thực hiện phân loại trạng thái mặn, còn giai đoạn sau hồi quy nồng độ mặn cho các mẫu có khả năng xảy ra xâm nhập mặn; và (iv) đánh giá mô hình bằng các chỉ tiêu phù hợp cho cả bài toán phân loại và hồi quy.
Kết quả thực nghiệm cho thấy hướng tiếp cận đề xuất đạt hiệu quả tốt. Mô hình có khả năng nhận diện tương đối chính xác nguy cơ xuất hiện mặn, đồng thời bám sát xu thế biến thiên nồng độ mặn theo thời gian tại các khu vực nghiên cứu. Đặc biệt, việc tách bài toán thành hai giai đoạn đã giúp xử lý hiệu quả hiện tượng “mặn nền” do số lượng lớn giá trị bằng 0 gây ra, giảm ảnh hưởng của mất cân bằng dữ liệu và cải thiện khả năng bắt các đỉnh mặn quan trọng. Kết quả này khẳng định XGBoost hai giai đoạn là một giải pháp phù hợp đối với bài toán dự báo xâm nhập mặn trong điều kiện dữ liệu thủy văn thực tế ở Việt Nam.
Bên cạnh những kết quả đạt được, nghiên cứu vẫn còn một số hạn chế. Chất lượng đầu ra của mô hình còn phụ thuộc đáng kể vào độ đầy đủ, tính liên tục và độ tin cậy của dữ liệu tại các trạm quan trắc. Một số yếu tố có ảnh hưởng lớn đến xâm nhập mặn như vận hành công trình thủy lợi, chế độ lấy nước nội đồng, lượng mưa cục bộ hoặc thay đổi hình thái lòng dẫn vẫn chưa được tích hợp đầy đủ trong bộ đặc trưng. Ngoài ra, phạm vi thực nghiệm hiện mới tập trung vào một số khu vực và một giai đoạn dữ liệu nhất định, do đó khả năng tổng quát hóa trong các điều kiện cực đoan hơn cần tiếp tục được kiểm chứng.
Trong thời gian tới, đề tài có thể được phát triển theo các hướng sau: mở rộng bộ dữ liệu theo thời gian và không gian để tăng tính đại diện; bổ sung thêm các biến đầu vào phản ánh vận hành hệ thống thủy lợi, khí tượng và đặc trưng địa hình; thử nghiệm các mô hình lai giữa học máy và học sâu hoặc các mô hình có khả năng khai thác tốt hơn phụ thuộc không gian–thời gian; đồng thời xây dựng cơ chế cập nhật dữ liệu gần thời gian thực để phục vụ cảnh báo sớm. Nếu được tích hợp vào hệ thống hỗ trợ ra quyết định, mô hình không chỉ có giá trị học thuật mà còn có tiềm năng hỗ trợ thiết thực cho công tác quản lý tài nguyên nước, sản xuất nông nghiệp và thích ứng với biến đổi khí hậu tại Đồng bằng sông Cửu Long.
Tóm lại, đề tài đã chứng minh rằng việc kết hợp phân tích dữ liệu thủy văn với các mô hình trí tuệ nhân tạo hiện đại là hướng đi có tính khả thi và hiệu quả cho bài toán dự báo, cảnh báo xâm nhập mặn. Kết quả nghiên cứu tạo nền tảng cho các bước phát triển tiếp theo hướng tới một hệ thống dự báo có độ tin cậy cao, có khả năng hỗ trợ vận hành thực tế và góp phần giảm thiểu tác động của xâm nhập mặn đối với phát triển bền vững của khu vực nghiên cứu.
 