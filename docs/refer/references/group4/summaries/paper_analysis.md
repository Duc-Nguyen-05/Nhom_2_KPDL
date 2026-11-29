# Phân tích chi tiết các nghiên cứu Nhóm 4: Mô hình số, Hệ thống cảnh báo và Quản lý

Nhóm này tập trung vào các nghiên cứu ứng dụng mô hình toán học (Numerical Modeling) để mô phỏng động lực học xâm nhập mặn, xây dựng hệ thống cảnh báo sớm và đề xuất các chiến lược quản lý tài nguyên nước bền vững.

---

## 1. [Review] Modeling Approaches in Coastal Aquifers
**Tên paper:** Modeling Approaches for Saltwater Intrusion in Coastal Aquifers: A Review (Ismail et al., 2024)

- **Bài toán:** Đánh giá tổng quan các phương pháp mô hình hóa xâm nhập mặn (XNM) tại các tầng chứa nước ven biển, các thách thức và định hướng tương lai.
- **Dataset:** Tổng hợp dữ liệu từ nhiều nghiên cứu trên thế giới, tập trung vào các kết quả đo đạc địa vật lý (ERT, VES) và số liệu thủy văn tầng chứa nước.
- **Phương pháp:** 
    - Phân tích các mô hình số phổ biến: **MODFLOW, SEAWAT, SUTRA, FEFLOW**.
    - Kết hợp dữ liệu địa chất thủy văn với các phương pháp thăm dò địa vật lý (Geophysical methods).
- **Kết quả:**
    - Xác định **SEAWAT** là tiêu chuẩn vàng để mô phỏng dòng chảy mật độ thay đổi và vận chuyển muối.
    - Nhấn mạnh vai trò của dữ liệu địa vật lý trong việc giảm độ bất định của mô hình (uncertainty reduction).
- **Điểm mạnh/Hạn chế:** 
    - *Điểm mạnh:* Cung cấp cái nhìn toàn diện về lịch sử và sự phát triển của các công cụ mô phỏng.
    - *Hạn chế:* Không đi sâu vào các thuật toán AI mới nổi trong việc thay thế mô hình vật lý.
- **Engineer Insights:** 
    - Khi xây dựng hệ thống dự báo lớn, cần ưu tiên tích hợp dữ liệu địa thực tế từ ERT (Electrical Resistivity Tomography) để hiệu chỉnh ranh giới mặn ban đầu của mô hình.

---

## 2. [Hệ thống cảnh báo] Nam Định Saltwater Intrusion Warning System
**Tên paper:** Xây dựng hệ thống cảnh báo, dự báo xâm nhập mặn tỉnh Nam Định (Dương Văn Hưng et al., 2025)

- **Bài toán:** Thiết kế và vận hành hệ thống tự động dự báo XNM 10 ngày cho tỉnh Nam Định (Việt Nam).
- **Dataset:** 
    - Biên thượng lưu: Lưu lượng, mực nước trạm thủy văn.
    - Biên phía biển: Thủy triều trạm hải văn.
    - Dữ liệu vận hành hồ chứa và lượng mưa khu vực.
- **Phương pháp:** 
    - Mô hình lõi: **MIKE 11 (HD - Thủy lực, AD - Truyền tải chất)**.
    - Tiền xử lý dữ liệu: **Python**.
    - Hiển thị & Cảnh báo: **GIS**, App di động (**Dart/Flutter**).
- **Kết quả:**
    - Hệ thống vận hành ổn định trong mùa khô 2024.
    - Dự báo chi tiết đến cấp xã, cung cấp bản đồ rủi ro theo kịch bản tần suất kiệt ($P=95\%$).
- **Điểm mạnh/Hạn chế:** 
    - *Điểm mạnh:* Tính ứng dụng thực tế cao, kết hợp nhuần nhuyễn giữa mô hình thủy lực và công nghệ phần mềm hiện đại.
    - *Hạn chế:* Đưa ra dự báo dựa trên kịch bản tĩnh từ thượng lưu, chưa xét đến các biến động đột ngột của điều tiết hồ chứa quốc tế.
- **Engineer Insights:** 
    - Cấu trúc hệ thống (Python backend -> MIKE Core -> Mobile UI) là blueprint hoàn hảo cho các dự án triển khai thực tế tại Việt Nam.

---

## 3. [Kịch bản/SEAWAT] Numerical Modelling for Island Aquifer
**Tên paper:** Integrating numerical modelling and scenario-based sensitivity analysis for saltwater intrusion management: case study of a complex heterogeneous island aquifer system (Sharan et al., 2023)

- **Bài toán:** Mô phỏng SWI tại đảo Vanuatu và đánh giá các chiến lược quản lý qua kịch bản.
- **Dataset:** Số liệu thực tế về K (độ dẫn thủy lực), độ rỗng (porosity), lượng mưa và vị trí các bãi rác/dầu khí tại vùng nghiên cứu.
- **Phương pháp:** Sử dụng **SEAWAT** kết hợp **Sensitivity Analysis** trên 7 kịch bản quản lý.
- **Kết quả:** 
    - Tăng cường nạp nước ngọt (Recharge) và sử dụng giếng tiêm (Injection wells) là các giải pháp hiệu quả nhất.
    - Nước biển dâng $0.3-1m$ không gây tác động lớn ngay lập tức nhưng thay đổi K (độ dẫn thủy lực) ảnh hưởng cực mạnh đến nêm mặn.
- **Điểm mạnh/Hạn chế:** 
    - *Điểm mạnh:* Mô phỏng được cả vận chuyển đa loại chất ô nhiễm (dầu, nước rỉ rác) đồng thời với mặn.
    - *Hạn chế:* Thiếu dữ liệu thực đo để hiệu chỉnh (hiệu chuẩn dựa trên kịch bản giả định).
- **Engineer Insights:** 
    - Tầm quan trọng của việc đặt giếng tiêm tại "toe" (chóp nêm mặn) để tối ưu hiệu quả đẩy mặn.

---

## 4. [Freshwater Pushback] Cơ chế đẩy lùi mặn từ thượng lưu
**Tên paper:** Defending Saltwater Intrusion: The Freshwater Pushback (Cai et al., 2025)

- **Bài toán:** Định lượng khả năng nước ngọt từ sông "đẩy lùi" sự xâm lấn của mặn do biến đổi khí hậu tại Hoa Kỳ.
- **Dataset:** Chuỗi số liệu 110 năm (Delaware Bay) và 152 trạm quan trắc ven biển Mỹ.
- **Phương pháp:** 
    - Mô hình số **SCHISM** (NAAC v1.0).
    - Machine Learning (**CNN**) để tái cấu trúc ranh giới mặn lịch sử.
- **Kết quả:** 
    - Chỉ cần tăng 10-35% lưu lượng nước ngọt có thể bù đắp hoàn toàn tác động của 0.5m nước biển dâng.
    - Chứng minh lưu lượng sông là biến số thống trị ranh giới mặn ở quy mô năm, vượt trên cả tác động của nước biển dâng trong ngắn hạn.
- **Điểm mạnh/Hạn chế:** 
    - *Điểm mạnh:* Sử dụng CNN cực kỳ hiệu quả để giải quyết bài toán thiếu hụt dữ liệu mô phỏng lịch sử dài hạn.
    - *Hạn chế:* Mô hình tổng quát có thể không phản ánh đúng các cửa sông có đặc thù can thiệp con người quá sâu vào lòng dẫn.
- **Engineer Insights:** 
    - "Dữ liệu hóa" lưu lượng sông thành một tham số điều khiển (control parameter) trong mô hình ML có thể đạt độ chính xác tương đương mô hình vật lý phức tạp.

---

## 5. [Simulation-Optimization] Tối ưu hóa quản lý XNM tại Đài Loan
**Tên paper:** A Simulation-Optimization Model for Seawater Intrusion Management at Pingtung Coastal Area, Taiwan (Huang & Chiu, 2018)

- **Bài toán:** Tìm chiến lược tiêm nước tối ưu (lưu lượng thấp nhất, hiệu quả cao nhất) để bảo vệ tầng chứa nước Pingtung.
- **Dataset:** Dữ liệu địa chất 5 tầng thủy văn và chuỗi số liệu 1999-2010.
- **Phương pháp:** 
    - Mô hình thay thế: **Artificial Neural Networks (ANNs)** thay thế SEAWAT.
    - Thuật toán tối ưu: **Differential Evolution (DE)**.
    - Kỹ thuật làm mịn lưới: **MODFLOW-LGR**.
- **Kết quả:** 
    - ANNs giúp giảm **98%** thời gian tính toán trong vòng lặp tối ưu hóa.
    - Xác định vị trí giếng tiêm ở phía sâu trong đất liền hiệu quả hơn sát biển.
- **Điểm mạnh/Hạn chế:** 
    - *Điểm mạnh:* Kết hợp xuất sắc giữa Deep Learning (làm surrogate model) và toán tối ưu.
    - *Hạn chế:* Quá trình huấn luyện ANNs ban đầu rất tốn thời gian và thiếu linh hoạt nếu cấu hình giếng thay đổi.
- **Engineer Insights:** 
    - Kỹ thuật **Surrogate Modeling** là chìa khóa để triển khai các hệ thống dự báo thời gian thực cần tối ưu hóa liên tục.
