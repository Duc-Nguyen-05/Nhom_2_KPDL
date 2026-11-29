# BÁO CÁO CHI TIẾT LỖI TRÍCH DẪN (CHÙA PHẦN 10 - 25)

Dưới đây là kết quả kiểm tra "soi lỗi" cực kì kĩ giữa `fixRef.md` và `references.bib` theo yêu cầu của bạn.

| Vị trí (Dòng) | Nội dung đoạn trích | Chỉ số hiện tại | Phân tích lỗi |
| :--- | :--- | :--- | :--- |
| **19** | "Hệ thức chuẩn Knudsen (S ≈ 1.806 × Cl)..." | `[21]` | **SAI HẬU QUẢ**: `[21]` là Chen2016 (XGBoost). Hệ thức vật lý Knudsen phải là **[12]** (Trần Đăng An). |
| **92** | "...cơ cấu nhận biết dữ liệu thưa thớt tự nhiên của XGBoost... [16], [23]" | `[16], [23]` | **SAI NGỮ CẢNH**: `[16]` là Li (Cửa sông), `[23]` là Prechelt (Early Stop). Thuật toán này thuộc về bài gốc XGBoost: **[21]** (Chen2016). |
| **191** | "Hệ số xác định R2 và Sai số tuyệt đối trung bình (MAE) [13], [24]" | `[24]` | **SAI KHOA HỌC**: `[24]` là Nash1970 (Dùng cho NSE). Trích cho MAE/R2 là không chính xác. |
| **210** | "chỉ số tương quan Matthews (MCC) là 0,7621 [15]... Kappa đạt 0,7545 [25]" | `[15]`, `[25]` | **Tạm ổn** nhưng nếu xóa [24], số [25] (Landis - Kappa) sẽ phải lùi về thành **[24]**. |

### Nhận xét chung:
- Các trích dẫn **[10]**, **[11]**, **[13]**, **[14]**, **[15]**, **[16]**, **[17]**, **[18]**, **[19]**, **[20]** đều khớp về mặt nội dung trích lục.
- Vấn đề lớn nhất là việc hoán đổi nhầm vị trí giữa bài thuật toán (Chen) và bài vật lý (Knudsen/Trần Đăng An) dẫn đến sai lệch kiến thức bài báo.

---
*Báo cáo được cập nhật sau khi rà soát phiên bản mới nhất.*
