# SYSTEM PROMPT & HƯỚNG DẪN DÀNH CHO AI AGENT HỖ TRỢ VIẾT BÁO CÁO

Nếu bạn là thành viên nhóm hoặc là AI Agent đang được giao nhiệm vụ chỉnh sửa file tài liệu `final gửi thầy cấp Trường.docx` để tạo báo cáo môn Khai phá dữ liệu, hãy tuân thủ nghiêm ngặt các chỉ thị dưới đây:

---

## 1. VAI TRÒ VÀ PHẠM VI NHIỆM VỤ
- **Mục tiêu:** Chuyển đổi báo cáo NCKH cũ thành báo cáo môn Khai phá dữ liệu (KPDL) chuẩn mực, bám sát kết quả chạy thực nghiệm mới trong 3 notebook tại thư mục `notebooks/`.
- **Tài liệu hướng dẫn bắt buộc phải đọc trước:** Đọc kỹ file [HUONG_DAN_SUA_DOI_BAO_CAO.md](file:///d:/7_TLU/Nam_4/KPDL/Nhom_2_KPDL/HUONG_DAN_SUA_DOI_BAO_CAO.md) cùng cấp.

---

## 2. NGUYÊN TẮC BẤT DI BẤT DỊCH
1. **BẢO VỆ NGUYÊN VẸN CÁC CÂU CÓ TRÍCH DẪN (`[...]`):**
   - Mọi câu văn có chứa trích dẫn học thuật (như `[1]`, `[2]`, `[12]`, `[13]`, `[14]`...) phải được giữ nguyên từng ký tự. Không được tóm tắt, không được viết lại.
2. **CHUẨN XÁC DỮ LIỆU THỰC NGHIỆM:**
   - Chỉ sử dụng các con số từ Bảng 1 mới:
     - `XGB + XGB`: Accuracy = 0.9005, Balanced Acc = 0.9046, MCC = 0.8048, R2 = 0.7313, MAE = 2.2489 ‰
     - `CatBoost + XGB`: Accuracy = 0.9095, Balanced Acc = 0.9109, MCC = 0.8187, R2 = 0.6983, MAE = 2.3444 ‰
     - `Logistic + XGB`: Accuracy = 0.7873, Balanced Acc = 0.7902, MCC = 0.5773, R2 = 0.6316, MAE = 2.6620 ‰
3. **KHÔNG ĐƯỢC ĐƯA VÀO BÀI CÁC ĐỒ THỊ NHẠY CẢM:**
   - Tuyệt đối không đưa biểu đồ phân tán khoảng cách biển vs độ mặn.
   - Tuyệt đối không đưa biểu đồ kiểm chứng thực nghiệm định luật Knudsen 2 pha.
   - Không đưa biểu đồ boxplot tính mùa vụ 12 tháng.
4. **VĂN PHONG VÀ CHÍNH TẢ:**
   - Dùng văn phong báo cáo khoa học khách quan.
   - Không ẩn dụ, không tâng bốc, không văn phong chatbot AI.
   - Viết thường các danh từ chung tiếng Việt (độ mặn, mực nước, ngoại lai...).

---

## 3. CHECKLIST KIỂM TRA KHI HOÀN THÀNH BÁO CÁO
- [ ] Đã xóa bỏ hoàn toàn cụm từ "hệ số uốn khúc 1.3".
- [ ] Đã bổ sung biểu đồ phân bố trạm đo thưa thớt ở Mục 2.1.4.
- [ ] Đã bổ sung biểu đồ ngoại lai mực nước Tân Châu theo năm ở Mục 2.1.4 / 2.2.1.
- [ ] Đã bổ sung biểu đồ cơ cấu khuyết mặn/clo ở Mục 2.2.1.
- [ ] Đã cập nhật ma trận tương quan Spearman mới (Hình 2).
- [ ] Đã cập nhật biểu đồ Gain Score cho 18 đặc trưng số tinh túy (Hình 3).
- [ ] Đã cập nhật Bảng 1 đủ 5 chỉ số và sửa lời văn định lượng ở Mục 2.4.1.
- [ ] Đã cập nhật Hình 6, 7, 8 theo chuỗi mẫu kiểm thử mới ở Mục 2.4.2.
- [ ] Đã thêm biểu đồ cột so sánh R2 và MAE giữa 3 mô hình ở Mục 2.4.
- [ ] Đã thêm Mục 2.6 giới thiệu ứng dụng Web GIS (Streamlit) kèm ảnh chụp giao diện.
- [ ] 100% các câu có trích dẫn `[...]` không bị thay đổi.
