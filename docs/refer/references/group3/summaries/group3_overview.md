# Tổng quan Nhóm 3: Các phương pháp nâng cao (Ensemble, Bayesian, Long Memory)

Nhóm nghiên cứu này chuyển dịch từ các mô hình học máy đơn lẻ (Nhóm 1) sang các khung kiến trúc phức tạp hơn, nhằm giải quyết 3 thách thức lớn của xâm nhập mặn:
1.  **Độ không chắc chắn (Uncertainty):** Từ cấu trúc mô hình và tham số.
2.  **Độ chính xác dài hạn:** Sự sụt giảm hiệu năng khi dự báo xa (> 7 ngày).
3.  **Sự kết hợp đa mô hình:** Tối ưu hóa điểm mạnh của các thuật toán khác nhau.

## 1. Bản đồ công nghệ Nhóm 3

| Phương pháp | Công nghệ chủ chốt | Mục tiêu chính | Nghiên cứu tiêu biểu |
| :--- | :--- | :--- | :--- |
| **Bayesian Averaging** | BMA, EM Algorithm | Giảm uncertainty, cung cấp khoảng tin cậy | Lin et al. (2019), Yin et al. (2024) |
| **Ensemble thông minh** | D-S Theory, Boosting (XGB, Cat, LGBM) | Tối ưu weights, xử lý dữ liệu phi tuyến mạnh | Roy & Datta (2020), Kassem et al. (2024) |
| **Thống kê nâng cao** | Fractional Diff, LMDAR | Dự báo dài hạn, giữ tính "nhớ dài" | Lin et al. (2025) |

## 2. Các phát hiện quan trọng (Key Findings)

### A. Hiệu quả của Ensemble không đồng nhất (Heterogeneous Ensemble)
*   Việc kết hợp các mô hình có bản chất toán học khác nhau (như ANFIS - mờ, SVR - kernel, RF - cây) mang lại dự báo ổn định hơn.
*   Lý thuyết bằng chứng **Dempster-Shafer** là công cụ mạnh mẽ để gán trọng số, vượt trội hơn so với việc chỉ dùng trung bình cộng đơn giản, đặc biệt khi các mô hình có performance không đồng đều.

### B. "Long Memory" - Chìa khóa cho dự báo dài hạn
*   Dữ liệu xâm nhập mặn không chỉ phụ thuộc vào giá trị tức thời mà còn có tính "nhớ" rất dài (Hurst index thường > 0.5).
*   **Sai phân phân số (Fractional Differencing)** giúp làm dừng chuỗi dữ liệu mà vẫn bảo tồn được các thông tin xu hướng lâu dài, điều mà sai phân số nguyên (d=1) thường làm mất đi.
*   Mô hình **LMDAR** cho thấy khả năng dự báo 30 ngày với NSE tốt hơn hẳn các mô hình Deep Learning (LSTM) vốn hay bị "drift" khi dự báo rolling dài ngày.

### C. Vai trò của biến Hydraulic Head và Khoảng cách
*   Trong các nghiên cứu tại UAE và Trung Quốc, **Hydraulic Head** (Cột nước thủy lực) và **Distance from coastline** (Khoảng cách tới bờ biển) luôn đứng đầu về mức độ quan trọng (Feature Importance).
*   T TDS (hoặc Chloride) có thể được ước lượng tương đối qua các công thức thực nghiệm tuyến tính dựa trên các biến này.

## 3. Đề xuất chiến lược Implementation cho dự án

Dựa trên kết quả nhóm 3, chúng ta nên áp dụng các kỹ thuật sau vào pipeline:

1.  **Preprocessing:** 
    *   Sử dụng toán tử sai phân phân số (Fractional differentiation) thay vì sai phân cứng (d=1).
    *   Tính toán Hurst index cho từng trạm để tùy chỉnh bậc sai phân $d$.

2.  **Model Architecture:**
    *   Giai đoạn 1: Sử dụng các mô hình Boosting mạnh (CatBoost/LightGBM) làm cơ sở.
    *   Giai đoạn 2: Xây dựng tầng Ensemble sử dụng BMA để cung cấp output dạng xác suất (Probability distribution).
    *   Giai đoạn 3: Đối với các bài toán dự báo xa (15-30 ngày), tích hợp thêm nhánh mô hình thống kê LMDAR.

3.  **Feature Engineering:**
    *   Ưu tiên thu thập và làm sạch dữ liệu Hydraulic Head (nếu có) và tính toán khoảng cách địa lý chính xác cho từng điểm quan trắc.
    *   Sử dụng MIC để phân tích độ trễ (lag-time) tối ưu thay vì chỉ dùng ACF/PACF truyền thống.

---
*Tổng hợp bởi AI Research Engineer - Dự án Saltwater Intrusion Prediction*
