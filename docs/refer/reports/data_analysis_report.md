# Báo cáo Phân tích Dữ liệu Xâm nhập mặn

Báo cáo này tập trung vào việc khám phá cấu trúc, đánh giá chất lượng và tìm hiểu mối quan hệ nội tại của các tập dữ liệu thủy văn và chất lượng nước nằm trong thư mục `project/rawdata`.

---

## 1. Khám phá Dữ liệu (Data Exploration)

### 1.1. Danh mục các tệp tin
Thư mục `rawdata` bao gồm 12 tệp tin chính:
*   **`CSDL_DSS1_20240109_1.csv`**: Tệp dữ liệu quan trọng nhất, chứa các chỉ số chất lượng nước (Chloride, Salinity, pH, Nutrients, Metal...) của nhiều trạm quan trắc từ năm 2019 đến 2021.
*   **10 tệp `[StationName]_WaterLevel_2018_2026_15min.csv`**: Dữ liệu mực nước theo thời gian thực (15 phút/lần) tại các trạm trọng điểm: Cần Thơ, Châu Đốc, Chợ Lách, Đại Ngãi, Đức Xuyên, Giang Sơn, Mỹ Thuận, Phụng Hiệp, Trà Vinh, Vị Thanh.
*   **`tanChauwaterLevel2016.json`**: Dữ liệu mực nước tại trạm Tân Châu năm 2016.

### 1.2. Xác định biến và ý nghĩa
| Nhóm biến | Các biến tiêu biểu | Kiểu dữ liệu | Ý nghĩa thực tế |
| :--- | :--- | :--- | :--- |
| **Mục tiêu (Target)** | `Salinity`, `CL` (Chloride) | Số (Float) | Chỉ số trực tiếp phản ánh mức độ xâm nhập mặn. |
| **Chất lượng nước** | `pH`, `DO`, `TSS`, `BOD5`, `COD` | Số (Float) | Phản ánh đặc tính môi trường nước khi nước mặn xâm lấn. |
| **Vị trí & Thời gian** | `longitude`, `latitude`, `Date` | Số/Thời gian | Định vị địa lý và xác định tính mùa vụ (mùa khô/mùa mưa). |
| **Thủy văn** | `WaterLevel` | Số (Float) | **Biến quan trọng**: Mực nước ảnh hưởng đến khả năng đẩy mặn hoặc tạo điều kiện cho mặn xâm nhập. |

---

## 2. Đánh giá Chất lượng Dữ liệu (Data Quality)

### 2.1. Dữ liệu thiếu (Missing Values)
*   **`CSDL_DSS1_20240109_1.csv`**: Độ đầy đủ cao (>99%). Một số ít giá trị thiếu ở `N_NH4` và `N_NO3`.
*   **Dữ liệu Mực nước**: Gần như không có dữ liệu thiếu, đảm bảo tính liên tục cho mô hình chuỗi thời gian.

### 2.2. Dữ liệu nhiễu và bất thường (Outliers)
*   **Mực nước**: Trạm Đại Ngãi và Tra Vinh có một số giá trị cực đoan phi thực tế (ví dụ: `-28.7m` hoặc `+29.7m`), cần lọc nhiễu.
*   **Độ mặn**: Các giá trị cao (>35‰) tại các trạm cửa sông được coi là dữ liệu thực tế trong mùa khô hạn mặn lịch sử.

---

## 3. Phân tích Thống kê và Mối quan hệ

### 3.1. Thống kê đặc trưng của Độ mặn (Salinity)
*   **Trung bình**: 4.53 ‰
*   **Lớn nhất**: 39.4 ‰
*   **Phân bổ**: Dữ liệu phân cực rõ rệt giữa các trạm nội đồng (ngọt) và các trạm cửa sông (biến động mặn mạnh).

### 3.2. Phân tích tương quan (Correlation) với Độ mặn
Hệ số tương quan Pearson cho thấy:
1.  **Chloride (CL) (r ≈ 1.0)**: Tương quan tuyến tính hoàn hảo.
2.  **TSS (r = 0.83)**: Tương quan thuận mạnh; độ mặn tăng thường kèm theo độ đục tăng.
3.  **Coliform (r = 0.67)**: Có sự tương quan đáng kể với vùng nước lợ.
4.  **Vĩ độ (Latitude) (r = -0.45)**: Tương quan nghịch; vĩ độ càng thấp (càng về phía biển) thì độ mặn trung bình càng cao.

---

## 4. Phân tích Chuỗi thời gian (Time-Series)

*   **Tính chu kỳ**: Dữ liệu mực nước thể hiện rõ tính chất bán nhật triều của biển Đông (2 đỉnh, 2 đáy mỗi ngày).
*   **Tính mùa vụ**: Xâm nhập mặn tập trung cao điểm từ tháng 2 đến tháng 6 hàng năm, trùng với thời kỳ lưu lượng nước ngọt từ thượng nguồn Me Kong về thấp nhất.

---

## 5. Kết luận và Giả thuyết

1.  **Giả thuyết 1**: Mực nước tại các trạm hạ lưu (Mỹ Thuận, Đại Ngãi) là biến dự báo quan trọng nhất cho sự xâm nhập mặn tức thời.
2.  **Giả thuyết 2**: Có thể sử dụng TSS làm biến chỉ báo (proxy) để ước lượng xu hướng mặn trong trường hợp thiếu dữ liệu cảm biến trực tiếp.
3.  **Nhận xét**: Tập dữ liệu đủ phong phú về cả không gian và thời gian để xây dựng các mô hình học máy vững chắc (Robust ML Models).
