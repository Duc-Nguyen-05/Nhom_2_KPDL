# Báo cáo lỗi trích dẫn và thứ tự Bibliography (Cấu trúc mới)

Sau khi kiểm tra chi tiết sự khớp giữa `fixRef.md` và `references.bib` theo quy tắc: **"Tài liệu nào được trích dẫn trước trong văn bản thì phải xuất hiện trước trong bibliography"**, tôi phát hiện một số sai lệch sau:

## 1. Sai lệch thứ tự xuất hiện (Appearance Order Conflicts)

| Tài liệu | Chỉ số hiện tại | Dòng xuất hiện đầu tiên | Vấn đề |
| :--- | :--- | :--- | :--- |
| **Chen2016XGBoost** | `[21]` | 92 | Xuất hiện trước `[20]` (dòng 123) nhưng lại có chỉ số lớn hơn. |
| **Lall1996KNN** | `[20]` | 123 | Xuất hiện sau `[21]` nhưng lại có chỉ số nhỏ hơn. |
| **Nash1970** | `[14]` | 191 | Xuất hiện sau `[15]` (dòng 21 trong văn bản hiện tại) nhưng lại có chỉ số nhỏ hơn. |
| **Li2025Modaomen** | `[15]` | 21 (Sai context) | Được trích dẫn tại dòng 21 cho NSE, nhưng thực tế bài này về Modaomen (dòng 40). |

## 2. Lỗi gán chỉ số sai ngữ cảnh (Context Mismatch)

*   **Dòng 21**: `... quy chuẩn kiểm định quốc tế [13], [15].`
    *   **Lỗi**: Chỉ số `[15]` (Li2025) đang được dùng để trích dẫn cho chỉ số **NSE**. Trong khi đó, bài báo gốc cho NSE là **Nash1970** (đang mang chỉ số `[14]`).
    *   **Hệ quả**: Làm đảo lộn thứ tự trích dẫn của bài `[14]` và `[15]`.

## 3. Đề xuất điều chỉnh

Để đảm bảo quy tắc "xuất hiện trước - xếp trước", cần thực hiện các thay đổi sau trong cả `references.bib` và `fixRef.md`:

1.  **Hoán đổi vị trí trong `references.bib`**:
    *   Đưa **Nash1970** (`[14]`) lên trước **Li2025Modaomen** (`[15]`) trong danh lục (nếu sửa lỗi context tại dòng 21).
    *   Đưa **Chen2016XGBoost** (`[21]`) lên trước **Lall1996KNN** (`[20]`).

2.  **Cập nhật chỉ số trong `fixRef.md`**:
    *   Dòng 21: Đổi `[15]` thành `[14]`.
    *   Dòng 92: Đổi `[21]` thành `[20]`.
    *   Dòng 123: Đổi `[20]` thành `[21]`.
    *   Cập nhật các vị trí khác tương ứng (Dòng 184, 191, 212...).

## 4. Kiểm tra các tài liệu không trích dẫn
*   Các bài `[26]`, `[27]`, `[28]` không xuất hiện trong văn bản. Đã được đẩy xuống cuối danh lục đúng quy tắc.
