# BÀI TẬP LỚN MÔN KHAI PHÁ DỮ LIỆU (DATA MINING)
## ĐỀ TÀI: XÂY DỰNG QUY TRÌNH THU THẬP, TIỀN XỬ LÝ VÀ KHAI PHÁ DỮ LIỆU THỦY VĂN PHỤC VỤ DỰ BÁO SỚM XÂM NHẬP MẶN VÙNG ĐBSCL

---

**Nhóm thực hiện:** Nhóm 2  
**Học phần:** Khai phá Dữ liệu (Data Mining)  
**Khoa / Trường:** Đại học Thủy Lợi (TLU)  
**Phương pháp tiếp cận:** Physically-Informed Machine Learning & Hybrid Two-Stage Modeling  

---

## MỤC LỤC
1. [Giới thiệu & Bối cảnh Đề tài](#1-giới-thiệu--bối-cảnh-đề-tài)
2. [Cấu trúc Cây Thư mục Dự án](#2-cấu-trúc-cây-thư-mục-dự-án)
3. [Kiến trúc Pipeline Khai phá Dữ liệu](#3-kiến-trúc-pipeline-khai-phá-dữ-liệu)
4. [Cơ sở Khoa học & Nền tảng Toán lý](#4-cơ-sở-khoa-học--nền-tảng-toán-lý)
5. [Phân tích & Khai phá Dữ liệu Chuyên sâu (EDA)](#5-phân-tích--khai-phá-dữ-liệu-chuyên-sâu-eda)
6. [Kết quả Thực nghiệm & Đánh giá So sánh](#6-kết-quả-thực-nghiệm--đánh-giá-so-sánh)
7. [Hướng dẫn Cài đặt & Thực thi (Google Colab & Local)](#7-hướng-dẫn-cài-đặt--thực-thi-google-colab--local)
8. [Định hướng Phát triển Ứng dụng Web (Web Demo)](#8-định-hướng-phát-triển-ứng-dụng-web-web-demo)

---

## 1. Giới thiệu & Bối cảnh Đề tài

### 1.1. Tính cấp thiết
Đồng bằng sông Cửu Long (ĐBSCL) là vựa lương thực lớn nhất Việt Nam, đóng góp trên 50% sản lượng lúa và 90% sản lượng gạo xuất khẩu của cả nước. Tuy nhiên, vùng đất này đang phải đối mặt với thách thức sinh tử từ hiện tượng **xâm nhập mặn** ngày càng sâu và khốc liệt do tác động kép của biến đổi khí hậu, nước biển dâng, và các hồ chứa thủy điện ở thượng nguồn suy giảm xả nước trong mùa khô. 

Các trận đại hạn mặn lịch sử năm 2016 và 2020 đã khiến ranh mặn $4‰$ lấn sâu vào đất liền hơn $100\text{ km}$, gây thiệt hại hàng ngàn tỷ đồng và đe dọa trực tiếp nguồn nước sinh hoạt của hàng triệu người dân.

### 1.2. Thách thức đối với Khai phá Dữ liệu Thủy văn
1. **Dữ liệu phân tán và cực kỳ thưa thớt (High Sparsity):** Mạng lưới quan trắc gồm hơn 350 trạm nhưng chỉ thu được khoảng 2,696 bản ghi trong vòng 5 năm (trung bình mỗi trạm chỉ có 7-8 lần quan trắc). Các mô hình chuỗi thời gian đơn biến truyền thống (ARIMA, LSTM) hoàn toàn không thể hội tụ trên từng trạm riêng lẻ.
2. **Hiện tượng bùng nổ điểm không (Zero-Inflation):** Hơn 75% thời gian trong năm tại các trạm sông là nước ngọt ($Salinity = 0‰$). Các thuật toán hồi quy thông thường sử dụng hàm mất mát MSE sẽ bị "kéo lệch" về 0, không có khả năng nhận diện các đỉnh mặn cực đoan nguy hiểm.
3. **Mâu thuẫn và nhiễu cảm biến thực địa:** Có tới 36.6% bản ghi trong tập dữ liệu thực tế xuất hiện mâu thuẫn vật lý (độ mặn $>0$ nhưng clorua $=0$ hoặc ngược lại) do lỗi cảm biến hoặc giới hạn đo.

### 1.3. Giải pháp Đề xuất
Dự án áp dụng phương pháp tiếp cận **Trí tuệ nhân tạo tích hợp tri thức vật lý thủy văn (Physically-Informed AI)**:
- Sử dụng **Hệ thức Knudsen** để khôi phục và làm sạch dữ liệu chéo giữa Độ mặn và Clorua.
- Sử dụng thuật toán **Stochastic PMM-KNN** để điền khuyết mực nước Tân Châu mà vẫn bảo tồn phương sai dao động triều tự nhiên.
- Xây dựng **Mô hình Không gian - Thời gian Toàn vùng (Global Spatial-Temporal Model)** kết hợp kiến trúc **Lai kép 2 Giai đoạn (Hybrid Two-Stage: XGBoost + XGBoost)** phân tách rủi ro: Lớp gác cổng phân loại trạng thái có mặn kết hợp lớp hồi quy phạt trọng số để bám sát đỉnh mặn cực đoan.

---

## 2. Cấu trúc Cây Thư mục Dự án

Cây thư mục được thiết kế theo chuẩn mực quốc tế của một dự án Khoa học Dữ liệu (Data Science / CRISP-DM), phân tách minh bạch giữa dữ liệu, mã nguồn thực thi, mô hình và tài liệu tham khảo:

```text
Nhom_2_KPDL/
│
├── README.md                                    # Báo cáo tổng quan dự án, kiến trúc pipeline & hướng dẫn
├── HUONG_DAN_SUA_DOI_BAO_CAO.md                 # Hướng dẫn chi tiết từng bước chuyển đổi báo cáo NCKH sang KPDL
├── AGENT_INSTRUCTIONS.md                        # Chỉ thị hệ thống dành cho AI Agent hỗ trợ viết báo cáo
├── requirements.txt                             # Danh mục các thư viện Python phục vụ huấn luyện và phân tích
│
├── data/                                        # Quản trị toàn bộ dữ liệu dự án
│   ├── raw/                                     # Dữ liệu gốc thô thu thập từ các trạm
│   │   ├── CSDL_DSS1_20240109_1.csv             # Dữ liệu chất lượng nước (MKDC: Độ mặn, Clo, TSS, Tọa độ)
│   │   └── TanChau_WaterLevel_2010_2026.csv     # Dữ liệu mực nước trạm Tân Châu (Crawl từ API MRC)
│   └── processed/                               # Dữ liệu sau các giai đoạn làm sạch và kỹ thuật đặc trưng
│       ├── salinity_cleaned.csv                 # Dữ liệu chất lượng nước sau làm sạch vật lý & khôi phục Knudsen
│       ├── tanchau_waterlevel_imputed.csv       # Dữ liệu mực nước Tân Châu sau điền khuyết PMM-KNN
│       └── salinity_features_final.csv          # Bộ 31 đặc trưng không gian-thời gian hoàn chỉnh
│
├── notebooks/                                   # Các Jupyter Notebooks thực thi tuần tự (Tương thích Google Colab)
│   ├── 00_crawl_water_level_mrc.ipynb           # Thu thập chuỗi mực nước Tân Châu qua API MRC (Highcharts TS)
│   ├── 01_exploratory_data_analysis.ipynb       # Khai phá & Phân tích dữ liệu chuyên sâu (EDA: Mực nước, Chất lượng nước, Ngoại lai)
│   ├── 02_physics_preprocessing_feature_eng.ipynb # Tiền xử lý vật lý, Knudsen, PMM-KNN & Trích xuất 31 đặc trưng
│   └── 03_model_training_comparative_eval.ipynb # Huấn luyện Baseline & Mô hình Lai kép, Tối ưu Optuna & Đánh giá so sánh
│
├── models/                                      # Lưu trữ mô hình đã huấn luyện & Metadata phục vụ suy luận
│   ├── xgb_classifier_gate.pkl                  # Mô hình Gác cổng (Stage 1: Binary Classifier phân loại mặn/ngọt)
│   ├── xgb_regressor_intensity.pkl              # Mô hình Hồi quy cực đoan (Stage 2: Regressor với phạt trọng số)
│   └── best_hybrid_pipeline_metadata.json       # Metadata: 24 đặc trưng tối ưu, siêu tham số Optuna & scaler
│
├── web_app/                                     # Khung ứng dụng Web Demo (Đáp ứng Yêu cầu 5 của Giảng viên)
│   ├── app.py                                   # Mã nguồn giao diện Web Streamlit hiển thị bản đồ GIS và dự báo độ mặn
│   └── requirements_web.txt                     # Thư viện riêng cho ứng dụng Web Demo
│
└── docs/                                        # Kho tài liệu học thuật & bài báo NCKH tham chiếu
    ├── pipeline/                                # Cơ sở lý thuyết, sơ đồ pipeline & kiến trúc mô hình
    │   ├── pipeline_co_so_ly_thuyet.md          # Chi tiết lý thuyết thủy văn, hóa học và machine learning
    │   ├── pipeline_method.md                   # Quy trình chi tiết luồng dữ liệu 5 giai đoạn
    │   └── pipeline_model.md                    # Kiến trúc mô hình lai kép và rào chắn Markov
    └── refer/                                   # Bài báo gốc, báo cáo, slides, hình ảnh biểu đồ thực nghiệm
        ├── figures/                             # Biểu đồ đánh giá so sánh, ma trận tương quan, feature importance
        ├── manuscripts/                         # Bản thảo báo cáo nghiên cứu khoa học
        ├── notebooks/                           # Các notebook tham chiếu nguyên bản
        └── reports/                             # Báo cáo phân tích dữ liệu tổng hợp
```

### Bảng giải thích chi tiết chức năng các thư mục:

| Thư mục / Tập tin | Vai trò và Ý nghĩa kỹ thuật |
| :--- | :--- |
| `data/raw/` | Chứa dữ liệu gốc nguyên bản, không chỉnh sửa trực tiếp bằng tay để đảm bảo tính tái lập (Reproducibility). |
| `data/processed/` | Lưu trữ kết quả đầu ra trung gian và dữ liệu đặc trưng sẵn sàng cho huấn luyện, tránh phải tính toán lại từ đầu. |
| `notebooks/` | Trái tim thực thi của đề tài gồm 4 notebooks được đánh số thứ tự từ `00_` đến `03_`. Thiết kế tách nhỏ từng cell, có chú thích markdown rõ ràng và tự động tương thích Google Colab / Local. |
| `models/` | Lưu trữ các file nhị phân (`.pkl`, `.json`) của mô hình tối ưu đã qua tuning siêu tham số với Optuna, sẵn sàng cho việc đóng gói API hoặc Web App. |
| `web_app/` | Module giao diện người dùng (Streamlit), cho phép người dùng nhập tọa độ hoặc chọn trạm trên bản đồ GIS để nhận cảnh báo xâm nhập mặn tức thì. |
| `docs/` | Lưu trữ tài liệu khoa học, bài báo tham khảo, sơ đồ pipeline và kết quả nghiên cứu đã được nghiệm thu. |

---

## 3. Kiến trúc Pipeline Khai phá Dữ liệu

Quy trình khai phá dữ liệu tuân thủ nghiêm ngặt 5 giai đoạn khoa học:

```mermaid
graph TD
    %% 1. THU THẬP & HỢP NHẤT DỮ LIỆU
    subgraph Giai_Doan_1 ["1. Thu thập & Hợp nhất Dữ liệu (Data Collection)"]
        A1[MRC API - Timeseries Mekong] -->|XHR Request| A2[Chuỗi Mực nước Tân Châu 2010-2026]
        A3[MKDC CSDL_DSS1] -->|Đọc file CSV| A4[Chất lượng nước: Độ mặn, Clo, TSS, Tọa độ]
        A2 & A4 --> A5[Bộ dữ liệu thô tổng hợp]
    end

    %% 2. TIỀN XỬ LÝ VẬT LÝ
    subgraph Giai_Doan_2 ["2. Tiền xử lý tích hợp Tri thức Vật lý (Physics-Informed Preprocessing)"]
        B1[Sanity Check: Loại bỏ mâu thuẫn cảm biến] --> B2[Nội suy chéo bằng Hệ thức Knudsen]
        B2 --> B3[Điền khuyết chuỗi mực nước bằng Stochastic PMM-KNN]
        B3 --> B4[Bảo toàn phương sai và chu kỳ triều tự nhiên]
    end

    %% 3. KỸ THUẬT & CHỌN LỌC ĐẶC TRƯNG
    subgraph Giai_Doan_3 ["3. Kỹ thuật & Chọn lọc Đặc trưng (Feature Engineering & Selection)"]
        C1[31 Đặc trưng: Chu kỳ Sin/Cos, Lags 1-7, Rolling Stats, Anomaly, Haversine]
        C1 --> C2[Phân tích Độ lợi thông tin - XGBoost Gain Analysis]
        C2 --> C3[Top 24 Đặc trưng Tinh túy - Giữ lại 95% Sức mạnh Mô hình]
    end

    %% 4. KIẾN TRÚC MÔ HÌNH LAI KÉP
    subgraph Giai_Doan_4 ["4. Huấn luyện Mô hình Lai kép (Hybrid Two-Stage Architecture)"]
        D1[Stage 1: XGBoost Classifier - Gác cổng phân loại mặn/ngọt]
        D2[Stage 2: XGBoost Regressor - Phạt trọng số Sample Weights]
        D1 & D2 --> D3[Rào chắn Markov: Triệt tiêu nhiễu ngọt và Bám sát đỉnh mặn]
    end

    %% 5. ĐÁNH GIÁ & ỨNG DỤNG
    subgraph Giai_Doan_5 ["5. Đánh giá So sánh & Triển khai (Evaluation & Deployment)"]
        E1[Đánh giá đa chiều: Balanced Acc, MCC, R2, MAE]
        E2[Phân tích Sai số Cực đoan - Worst Predictions Analysis]
        E3[Web App Streamlit - Trực quan hóa GIS & Dự báo]
    end

    Giai_Doan_1 --> Giai_Doan_2
    Giai_Doan_2 --> Giai_Doan_3
    Giai_Doan_3 --> Giai_Doan_4
    Giai_Doan_4 --> Giai_Doan_5
```

---

## 4. Cơ sở Khoa học & Nền tảng Toán lý

Khác với các tiếp cận học máy "hộp đen" thông thường, đề tài lồng ghép chặt chẽ các định luật thủy văn và hóa học thực địa vào toàn bộ quy trình:

### 4.1. Hệ thức Hóa học Thủy vực Knudsen (Knudsen Relation)
Nước biển tại vùng cửa sông có tỷ lệ thành phần các ion chính tương đối ổn định. Mối quan hệ giữa Độ mặn ($Salinity - S\text{ ‰}$) và nồng độ ion Clorua ($Chlorinity - Cl\text{ ‰}$) tuân theo định luật Knudsen:
$$Salinity = 1.80655 \times Chlorinity$$
- **Ứng dụng làm bộ lọc dối trá (Physical Scrubbing):** Nếu một trạm báo $Salinity > 0$ nhưng $Cl = 0$ (hoặc ngược lại), hệ thống nhận diện đây là lỗi hỏng cảm biến và chuyển về giá trị thiếu (`NaN`).
- **Khôi phục dữ liệu chéo (Cross-Imputation):** Cho phép phục hồi chính xác giá trị độ mặn nếu chỉ có cảm biến Clo hoạt động (hoặc ngược lại), giúp cứu vãn 36.6% số bản ghi bị lỗi trong dữ liệu thô.

### 4.2. Khoảng cách Địa lý đến Cửa biển Gần nhất (Haversine Distance)
Khoảng cách từ tọa độ từng trạm quan trắc đến 11 cửa biển chính vùng Đồng bằng sông Cửu Long (Cửa Tiểu, Cửa Đại, Hàm Luông, Cổ Chiên, Cung Hầu, Định An, Trần Đề, Mỹ Thanh, Gành Hào, Bồ Đề, Sông Đốc) được tính toán theo công thức khoảng cách Haversine đường chim bay trên mặt cầu Trái Đất (bán kính R = 6.371 km).

### 4.3. Điền khuyết Mực nước bằng Stochastic PMM-KNN
Khi chuỗi mực nước Tân Châu bị đứt gãy, việc dùng phép nội suy tuyến tính sẽ làm "phẳng đồ thị" (flatlining), làm mất biên độ dao động triều tự nhiên. Thuật toán **Predictive Mean Matching kết hợp K-láng giềng gần nhất (PMM-KNN, $K=5$)** tìm kiếm các ngày có điều kiện tương đồng trong lịch sử và lấy mẫu ngẫu nhiên để bù đắp. Phương pháp này bảo toàn trọn vẹn phương sai và cấu trúc đa đỉnh của thủy triều.

### 4.4. Kiến trúc Lai kép 2 Giai đoạn (Hybrid Two-Stage) & Phạt Trọng số
Để giải quyết hiện tượng bùng nổ điểm không (Zero-Inflation):
1. **Giai đoạn 1 (Gác cổng - Classifier):** Mô hình phân loại nhị phân dự báo xác suất xuất hiện mặn $P(S \ge 0.5‰)$. Áp dụng trọng số bù trừ động để xử lý tình trạng mất cân bằng giữa ngày ngọt và mặn.
2. **Giai đoạn 2 (Định lượng - Regressor):** Mô hình hồi quy chỉ được huấn luyện trên tập mẫu có mặn thực tế. Áp dụng kỹ thuật **Phạt trọng số (Sample Weights)** lấy nồng độ mặn làm trọng số: mẫu có độ mặn càng cao thì hình phạt sai số càng nặng, ép thuật toán phải bám sát các đỉnh mặn cực đoan (30‰ - 38‰).
3. **Tích hợp Rào chắn Logic:**
   $$Prediction = \begin{cases} 0 & \text{nếu } P(S \ge 0.5‰) < \text{Threshold} \\ E[S \mid S \ge 0.5‰] & \text{nếu } P(S \ge 0.5‰) \ge \text{Threshold} \end{cases}$$

---

## 5. Phân tích & Khai phá Dữ liệu Chuyên sâu (EDA)

Notebook `01_exploratory_data_analysis.ipynb` thực hiện khai phá dữ liệu toàn diện qua các góc nhìn:

### 5.1. Khai phá Dữ liệu Chất lượng Nước (MKDC Dataset)
- **Kiểm toán Ma trận Chéo Salinity - CL:**
  - Tổng số bản ghi quan sát: $2,696$ mẫu tại $353$ trạm.
  - Số bản ghi có cả Salinity & CL $>0$: $1,561$ mẫu ($57.9\%$).
  - Số bản ghi nước ngọt tuyệt đối ($Salinity = CL = 0$): $147$ mẫu ($5.5\%$).
  - **Mâu thuẫn cảm biến:** $988$ bản ghi ($36.6\%$) xuất hiện nghịch lý (323 mẫu có mặn nhưng không có clo; 665 mẫu có clo nhưng mặn báo 0).
- **Kiểm toán Thực nghiệm Hệ thức Knudsen:** Biểu đồ tương quan tuyến tính trên tập mẫu chuẩn đạt $R^2 \approx 0.999$, khẳng định cơ sở khoa học vững chắc của việc dùng Knudsen để khôi phục $36.6\%$ dữ liệu bị mất mát.
- **Phân tích Bùng nổ Điểm Không (Zero-Inflation):** Hơn $75\%$ mẫu dữ liệu nằm trong ngưỡng nước ngọt ($<0.5‰$), trong khi phần còn lại phân phối đuôi nặng (Heavy-tailed) kéo dài đến $39‰$.

### 5.2. Khai phá Dữ liệu Mực nước Thượng nguồn Tân Châu (MRC Dataset)
- **Phân tích Khuyết thiếu (Missing Gaps):** Thống kê tỷ lệ thiếu dữ liệu theo năm và theo tháng, vẽ biểu đồ dòng thời gian xác định chính xác các khoảng đứt gãy tín hiệu đo để áp dụng PMM-KNN.
- **Phân tích Ngoại lai Thủy văn (Hydrological Outlier Analysis):**
  - *Ngoại lai kỹ thuật (Lỗi cảm biến):* Phát hiện các giá trị âm phi lý (ví dụ: mực nước $-28\text{ m}$) do trục trặc đường truyền hoặc lỗi sensor $\rightarrow$ Loại bỏ và chuyển về `NaN`.
  - *Ngoại lai tự nhiên / Biến cố cực đoan (Pseudo Outliers):* Các đỉnh mực nước cao vọt trong mùa lũ đầu nguồn hoặc các đáy mực nước thấp kỷ lục trong đợt hạn mặn lịch sử El Nino (2016, 2020) được chứng minh là có tính liên tục theo chuỗi thời gian (nhất quán với các ngày lân cận) $\rightarrow$ **Bảo toàn nguyên vẹn** để làm tín hiệu huấn luyện cho mô hình.
- **Phân tích Tương quan Trễ Thủy lực (Cross-Correlation Function - CCF):** Đồ thị CCF giữa mực nước Tân Châu ở các độ trễ ($t-1$ đến $t-7$) và độ mặn hạ lưu chứng minh rõ: trạm trung lưu chịu ảnh hưởng trễ 1-3 ngày, còn trạm ven biển chịu ảnh hưởng trễ 5-7 ngày.

---

## 6. Kết quả Thực nghiệm & Đánh giá So sánh

Nghiên cứu đánh giá hiệu năng giữa 3 cấu hình kiến trúc lai kép hai giai đoạn (đã tối ưu siêu tham số độc lập bằng Optuna qua 30 trials và áp dụng kỹ thuật Probability Stacking + Sample Weights) trên tập kiểm thử độc lập 20% (442 mẫu):

| Kiến trúc mô hình | Accuracy | Balanced Acc | MCC | $R^2$ Score | MAE (‰) | Đánh giá năng lực thực tế |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **XGBoost + XGBoost (Đề xuất tối ưu)** | **0.9005** | **0.9046** | **0.8048** | **0.7313** | **2.2489** | **Hiệu năng toàn diện cao nhất.** Khả năng bám sát các đỉnh mặn cực đoan xuất sắc, sai số MAE thấp nhất (2.2489 ‰) và hệ số xác định $R^2$ đạt 0.7313. |
| **CatBoost + XGBoost** | **0.9095** | **0.9109** | **0.8187** | 0.6983 | 2.3444 | Khả năng gác cổng phân loại nhị phân tốt nhất (MCC đạt 0.8187), nhưng ở pha hồi quy bám đỉnh cực đoan kém hơn một chút so với XGB + XGB. |
| **Logistic Regression + XGBoost** | 0.7873 | 0.7902 | 0.5773 | 0.6316 | 2.6620 | Ranh giới tuyến tính của Logistic Regression bộc lộ rõ hạn chế khi phân loại, kéo theo sai số MAE cao nhất (2.6620 ‰). |

> [!TIP]
> Chi tiết quy trình chuyển đổi báo cáo NCKH sang báo cáo môn Khai phá dữ liệu và hướng dẫn các thành viên nhóm/AI Agent thao tác trên file Word được trình bày tại:
> - [HUONG_DAN_SUA_DOI_BAO_CAO.md](file:///d:/7_TLU/Nam_4/KPDL/Nhom_2_KPDL/HUONG_DAN_SUA_DOI_BAO_CAO.md)
> - [AGENT_INSTRUCTIONS.md](file:///d:/7_TLU/Nam_4/KPDL/Nhom_2_KPDL/AGENT_INSTRUCTIONS.md)

---

## 7. Hướng dẫn Cài đặt & Thực thi (Google Colab & Local)

### 7.1. Chạy trên Google Colab (Khuyên dùng)
Toàn bộ mã nguồn trong các notebook được tích hợp cơ chế **Auto Path Detection**, tự động nhận diện môi trường làm việc. Bạn chỉ cần thực hiện 3 bước đơn giản:

1. **Bước 1:** Tải toàn bộ thư mục `Nhom_2_KPDL` lên Google Drive cá nhân theo đường dẫn:  
   `MyDrive/Nhom_2_KPDL`
2. **Bước 2:** Mở Google Colab, kết nối GPU/CPU runtime.
3. **Bước 3:** Mở và chạy lần lượt 4 notebooks trong thư mục `notebooks/`:
   - `00_crawl_water_level_mrc.ipynb`: Thu thập chuỗi mực nước Tân Châu.
   - `01_exploratory_data_analysis.ipynb`: Chạy toàn bộ các phân tích khai phá dữ liệu chuyên sâu.
   - `02_physics_preprocessing_feature_eng.ipynb`: Làm sạch vật lý, tạo 31 đặc trưng và xuất tập dữ liệu tinh gọn.
   - `03_model_training_comparative_eval.ipynb`: Huấn luyện, tối ưu Optuna, đánh giá so sánh và lưu mô hình vào `models/`.

### 7.2. Chạy trên Máy tính Cục bộ (Local)
1. **Cài đặt môi trường Python (>= 3.9):**
   ```bash
   git clone <repo-url>
   cd Nhom_2_KPDL
   pip install -r requirements.txt
   ```
2. **Khởi chạy Jupyter Notebook / JupyterLab:**
   ```bash
   jupyter lab
   ```
3. Mở các notebook trong thư mục `notebooks/` và thực thi theo tuần tự.

---

## 8. Định hướng Phát triển Ứng dụng Web (Web Demo)

Nhằm đáp ứng yêu cầu số 5 của giảng viên về việc phát triển ứng dụng kết quả thực nghiệm, dự án đã xây dựng sẵn module `web_app/` bằng thư viện **Streamlit**:
- **Bản đồ GIS Tương tác:** Sử dụng Folium và Plotly hiển thị toàn bộ mạng lưới trạm quan trắc trên nền bản đồ số ĐBSCL. Màu sắc biểu diễn cấp độ rủi ro xâm nhập mặn (Xanh: An toàn $<0.5‰$, Vàng: Cảnh báo $0.5 - 4‰$, Đỏ: Nguy hại $>4‰$).
- **Dự báo Độ mặn Tức thời:** Người dùng có thể chọn một trạm trên bản đồ hoặc nhập tọa độ bất kỳ, cùng với số liệu mực nước thượng nguồn Tân Châu. Hệ thống tải mô hình lai kép từ `models/` và trả về kết quả dự báo 7 ngày tới theo thời gian thực.
- **Khởi chạy ứng dụng Web Demo:**
   ```bash
   pip install -r web_app/requirements_web.txt
   streamlit run web_app/app.py
   ```

---
*Bản quyền dự án thuộc về Nhóm 2 - Môn Khai phá Dữ liệu, Trường Đại học Thủy Lợi.*
