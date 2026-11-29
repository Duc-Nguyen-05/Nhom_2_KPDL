"""
ỨNG DỤNG WEB CẢNH BÁO SỚM XÂM NHẬP MẶN ĐỒNG BẰNG SÔNG CỬU LONG (MEKONG SALINITY AI)
Bài tập lớn môn Khai phá Dữ liệu - Nhóm 2 - Trường Đại học Thủy Lợi (TLU)
"""

import streamlit as st
import pandas as pd
import numpy as np
import os
import json
import math
from pathlib import Path
from datetime import datetime

# Cấu hình giao diện Streamlit
st.set_page_config(
    page_title="Mekong Salinity AI - Dự Báo Xâm Nhập Mặn ĐBSCL",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Đường dẫn thư mục
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
DATA_DIR = BASE_DIR / "data"

# Tọa độ các cửa biển chính của vùng Đồng bằng sông Cửu Long
RIVER_MOUTHS = [
    {"name": "Cửa Tiểu (Tiền Giang)", "lat": 10.25, "lon": 106.75},
    {"name": "Cửa Đại (Bến Tre)", "lat": 10.20, "lon": 106.77},
    {"name": "Hàm Luông (Bến Tre)", "lat": 10.02, "lon": 106.63},
    {"name": "Cổ Chiên (Trà Vinh)", "lat": 9.92, "lon": 106.58},
    {"name": "Cung Hầu (Trà Vinh)", "lat": 9.85, "lon": 106.53},
    {"name": "Định An (Trà Vinh/Sóc Trăng)", "lat": 9.53, "lon": 106.32},
    {"name": "Trần Đề (Sóc Trăng)", "lat": 9.48, "lon": 106.20},
    {"name": "Mỹ Thanh (Sóc Trăng)", "lat": 9.35, "lon": 106.05},
    {"name": "Gành Hào (Bạc Liêu/Cà Mau)", "lat": 9.02, "lon": 105.45},
    {"name": "Bồ Đề (Cà Mau)", "lat": 8.75, "lon": 105.15},
    {"name": "Sông Đốc (Cà Mau)", "lat": 9.05, "lon": 104.80}
]

TAN_CHAU_LAT = 10.903
TAN_CHAU_LON = 105.234

def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2.0)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0)**2
    return R * 2.0 * math.asin(math.sqrt(a))

def get_min_sea_dist(lat, lon):
    dists = [haversine(lat, lon, m['lat'], m['lon']) for m in RIVER_MOUTHS]
    return min(dists)

# Danh sách một số trạm tiêu biểu tại ĐBSCL
SAMPLE_STATIONS = {
    "Trạm Đại Ngãi (Sóc Trăng)": {"lat": 9.61, "lon": 106.02, "elev": 0.5},
    "Trạm Trà Vinh (Trà Vinh)": {"lat": 9.93, "lon": 106.34, "elev": 0.8},
    "Trạm Chợ Lách (Bến Tre)": {"lat": 10.25, "lon": 106.12, "elev": 1.2},
    "Trạm Mỹ Thuận (Tiền Giang/Vĩnh Long)": {"lat": 10.28, "lon": 105.90, "elev": 1.5},
    "Trạm Vị Thanh (Hậu Giang)": {"lat": 9.78, "lon": 105.47, "elev": 0.6},
    "Trạm Cần Thơ (Sông Hậu)": {"lat": 10.03, "lon": 105.78, "elev": 1.4},
    "Trạm Phụng Hiệp (Hậu Giang)": {"lat": 9.80, "lon": 105.83, "elev": 0.7},
    "Trạm Gành Hào (Cà Mau/Bạc Liêu)": {"lat": 9.05, "lon": 105.42, "elev": 0.3}
}

# Tiêu đề chính
st.markdown("<h1 style='text-align: center; color: #1e3d59;'>HỆ THỐNG CẢNH BÁO SỚM XÂM NHẬP MẶN VÙNG ĐBSCL</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.15rem; color: #17b978;'>Phương pháp tiếp cận: Trí tuệ nhân tạo tích hợp tri thức vật lý thủy văn (Physically-Informed AI)</p>", unsafe_allow_html=True)
st.markdown("---")

# Thanh điều khiển (Sidebar)
st.sidebar.header("BẢNG ĐIỀU KHIỂN DỰ BÁO")
st.sidebar.markdown("Nhập các thông số thủy văn và vị trí địa lý cần đánh giá nguy cơ xâm nhập mặn:")

mode = st.sidebar.radio("Chế độ chọn vị trí:", ["Chọn trạm tiêu biểu trong mạng lưới", "Nhập tọa độ thực địa bất kỳ"])

if mode == "Chọn trạm tiêu biểu trong mạng lưới":
    selected_st_name = st.sidebar.selectbox("Chọn trạm quan trắc:", list(SAMPLE_STATIONS.keys()))
    st_info = SAMPLE_STATIONS[selected_st_name]
    lat = st_info["lat"]
    lon = st_info["lon"]
    elev = st_info["elev"]
    st.sidebar.info(f"Vĩ độ: {lat}°N | Kinh độ: {lon}°E | Cao độ: {elev}m")
else:
    lat = st.sidebar.number_input("Vĩ độ (Latitude °N):", min_value=8.5, max_value=11.5, value=9.61, step=0.01)
    lon = st.sidebar.number_input("Kinh độ (Longitude °E):", min_value=104.5, max_value=107.0, value=106.02, step=0.01)
    elev = st.sidebar.number_input("Cao độ tuyệt đối Z.Elev (m):", min_value=-5.0, max_value=20.0, value=0.5, step=0.1)

st.sidebar.markdown("---")
st.sidebar.subheader("Điều kiện thủy văn thượng nguồn (Tân Châu)")
forecast_date = st.sidebar.date_input("Ngày dự báo:", datetime.now())
tanchau_wl = st.sidebar.slider("Mực nước Tân Châu hiện tại (m):", min_value=0.3, max_value=4.5, value=1.15, step=0.05,
                               help="Mực nước thực đo hoặc dự báo xả lũ/hạn hán tại trạm cửa ngõ Tân Châu (sông Tiền).")
tanchau_anomaly = st.sidebar.slider("Độ dị thường so với cùng kỳ lịch sử (m):", min_value=-1.5, max_value=1.5, value=-0.35, step=0.05,
                                    help="Giá trị âm thể hiện dòng chảy cạn kiệt hơn bình thường do hạn hán El Nino.")

predict_btn = st.sidebar.button("THỰC THI DỰ BÁO ĐỘ MẶN", type="primary")

# Tính toán các đặc trưng kỹ thuật
dist_sea = get_min_sea_dist(lat, lon)
dist_tanchau = haversine(lat, lon, TAN_CHAU_LAT, TAN_CHAU_LON)
day_of_year = forecast_date.timetuple().tm_yday
month = forecast_date.month

day_sin = math.sin(2 * math.pi * day_of_year / 365.25)
day_cos = math.cos(2 * math.pi * day_of_year / 365.25)
month_sin = math.sin(2 * math.pi * month / 12.0)
month_cos = math.cos(2 * math.pi * month / 12.0)

# Dự báo bằng Model hoặc Mô phỏng Thủy lực
clf_path = MODELS_DIR / "xgb_classifier_gate.pkl"
reg_path = MODELS_DIR / "xgb_regressor_intensity.pkl"
meta_path = MODELS_DIR / "best_hybrid_pipeline_metadata.json"

models_available = clf_path.exists() and reg_path.exists()

prob_salty = 0.0
predicted_salinity = 0.0

if models_available:
    try:
        import joblib
        clf_model = joblib.load(clf_path)
        reg_model = joblib.load(reg_path)
        
        with open(meta_path, 'r', encoding='utf-8') as f:
            metadata = json.load(f)
        feature_cols = metadata.get('features', [])
        
        feature_dict = {
            'latitude': lat,
            'longitude': lon,
            'Z.Elev': elev,
            'Dist_to_Sea_Nearest': dist_sea,
            'Dist_to_TanChau': dist_tanchau,
            'DayOfYear_Sin': day_sin,
            'DayOfYear_Cos': day_cos,
            'Month_Sin': month_sin,
            'Month_Cos': month_cos,
            'TanChau_WL_Mean': tanchau_wl,
            'TanChau_WL_Lag1': tanchau_wl,
            'TanChau_WL_Lag2': tanchau_wl,
            'TanChau_WL_Lag3': tanchau_wl,
            'TanChau_WL_Lag4': tanchau_wl,
            'TanChau_WL_Lag5': tanchau_wl,
            'TanChau_WL_Lag6': tanchau_wl,
            'TanChau_WL_Lag7': tanchau_wl,
            'TanChau_WL_Rolling_Mean7': tanchau_wl,
            'TanChau_WL_Rolling_Max7': tanchau_wl + 0.1,
            'TanChau_WL_Rolling_Std7': 0.05,
            'TanChau_WL_Anomaly': tanchau_anomaly,
            'TanChau_lag5_Anomaly': tanchau_anomaly,
            'Interaction_Sea_TanChau': dist_sea / (tanchau_anomaly + 5.0)
        }
        
        X_infer = pd.DataFrame([feature_dict])
        for c in feature_cols:
            if c not in X_infer.columns:
                X_infer[c] = 0.0
        X_infer = X_infer[feature_cols]
        
        prob_salty = float(clf_model.predict_proba(X_infer)[:, 1][0])
        raw_reg = float(reg_model.predict(X_infer)[0])
        
        if prob_salty >= 0.45:
            predicted_salinity = max(0.0, raw_reg)
        else:
            predicted_salinity = 0.0
    except Exception as e:
        models_available = False

if not models_available:
    is_dry_season = month in [2, 3, 4, 5, 6]
    season_factor = 1.0 if is_dry_season else 0.1
    wl_push = max(0.1, tanchau_wl)
    
    simulated_val = 32.0 * math.exp(-0.045 * dist_sea) * (1.8 / wl_push) * season_factor
    if tanchau_anomaly < 0:
        simulated_val *= (1.0 + abs(tanchau_anomaly) * 0.4)
    
    prob_salty = 1.0 / (1.0 + math.exp(0.08 * (dist_sea - 50.0))) if is_dry_season else 0.05
    predicted_salinity = simulated_val if prob_salty >= 0.35 else 0.0

# Bố cục giao diện chính
tab1, tab2, tab3 = st.tabs(["Kết quả dự báo & cảnh báo", "Bản đồ GIS xâm nhập mặn", "Khuyến nghị sử dụng nước"])

with tab1:
    st.subheader("KẾT QUẢ DỰ BÁO TẠI VỊ TRÍ KHẢO SÁT")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(label="Khoảng cách ra biển (đường chim bay)", value=f"{dist_sea:.1f} km")
    with col2:
        st.metric(label="Khoảng cách đến Tân Châu", value=f"{dist_tanchau:.1f} km")
    with col3:
        st.metric(label="Xác suất xuất hiện mặn (P >= 0.5‰)", value=f"{prob_salty*100:.1f} %",
                  delta="Rủi ro cao" if prob_salty >= 0.5 else "An toàn", delta_color="inverse")
    with col4:
        st.metric(label="Độ mặn dự báo", value=f"{predicted_salinity:.2f} ‰",
                  delta="Vượt ngưỡng an toàn" if predicted_salinity >= 1.0 else "Nước ngọt", delta_color="inverse")
    
    st.markdown("---")
    
    if predicted_salinity < 0.5:
        st.success(f"Trạng thái: Nước ngọt an toàn ({predicted_salinity:.2f} ‰)\n\nNguồn nước an toàn cho sinh hoạt và tưới tiêu nông nghiệp.")
    elif 0.5 <= predicted_salinity < 1.0:
        st.warning(f"Trạng thái: Bắt đầu nhiễm mặn ({predicted_salinity:.2f} ‰)\n\nĐộ mặn vượt ngưỡng chịu đựng của một số cây ăn trái nhạy cảm (sầu riêng, chôm chôm). Cần kiểm tra độ mặn trước khi lấy nước.")
    elif 1.0 <= predicted_salinity < 4.0:
        st.error(f"Trạng thái: Nước lợ nguy hại ({predicted_salinity:.2f} ‰)\n\nKhông được lấy nước vào nội đồng. Đóng các cống ngăn mặn.")
    else:
        st.error(f"Trạng thái: Xâm nhập mặn cực đoan ({predicted_salinity:.2f} ‰)\n\nBáo động khẩn cấp! Nước mặn lấn sâu nghiêm trọng. Đình chỉ lấy nước trên sông chính.")

    if not models_available:
        st.info("Hệ thống đang chạy chế độ mô phỏng thủy văn vật lý do tệp mô hình trong thư mục models chưa được tạo. Chạy Notebook 03_model_training_comparative_eval.ipynb để xuất file mô hình pkl.")

with tab2:
    st.subheader("Bản đồ phân bố các cửa sông và vị trí khảo sát")
    try:
        import folium
        from streamlit_folium import folium_static
        
        m = folium.Map(location=[lat, lon], zoom_start=9, tiles="CartoDB positron")
        
        for mouth in RIVER_MOUTHS:
            folium.Marker(
                [mouth['lat'], mouth['lon']],
                popup=f"Cửa biển: {mouth['name']}",
                icon=folium.Icon(color="blue", icon="tint")
            ).add_to(m)
            
        folium.Marker(
            [TAN_CHAU_LAT, TAN_CHAU_LON],
            popup="Trạm Tân Châu (Đầu nguồn sông Tiền)",
            icon=folium.Icon(color="green", icon="cloud")
        ).add_to(m)
        
        marker_color = "green" if predicted_salinity < 0.5 else ("orange" if predicted_salinity < 4.0 else "red")
        folium.Marker(
            [lat, lon],
            popup=f"Vị trí khảo sát: {predicted_salinity:.2f} ‰ (P={prob_salty*100:.1f}%)",
            icon=folium.Icon(color=marker_color, icon="exclamation-circle")
        ).add_to(m)
        
        folium_static(m, width=1050, height=520)
    except Exception:
        st.write(f"Tọa độ khảo sát: {lat}°N, {lon}°E. Khoảng cách ra biển gần nhất: {dist_sea:.1f} km.")

with tab3:
    st.subheader("Khuyến nghị vận hành cống và lấy nước nông nghiệp")
    
    st.markdown("""
    | Loại cây trồng / Mục đích sử dụng | Ngưỡng mặn tối đa | Khuyến nghị vận hành |
    | :--- | :---: | :--- |
    | **Cây Sầu riêng, Chôm chôm, Bưởi da xanh** | **0.5 ‰** | Không tưới nước khi độ mặn $\ge 0.5‰$. Cần đo độ mặn tại mương vườn trước khi bơm. |
    | **Cây Lúa (giai đoạn trỗ bông)** | **1.0 ‰** | Đóng cống nếu độ mặn $>1.0‰$ để tránh lép hạt. |
    | **Cây Lúa (giai đoạn đẻ nhánh)** | **2.0 ‰** | Có thể tưới cầm chừng nếu cấp bách, nhưng cần thau chua rửa mặn khi có nước ngọt. |
    | **Nước sinh hoạt ăn uống** | **1.0 ‰** | Ngưng lấy nước vào nhà máy cấp nước sinh hoạt khi mặn vượt $1.0‰$. |
    | **Vận hành cống ngăn mặn** | **1.0 ‰** | Đóng cống ngăn mặn khi triều dâng. Mở cống lấy nước khi triều rút và độ mặn $<1.0‰$. |
    """)

st.markdown("---")
st.markdown("<p style='text-align: center; color: #7f8c8d; font-size: 0.9rem;'>Nhóm 2 - Khai phá dữ liệu thủy văn phục vụ dự báo sớm xâm nhập mặn vùng Đồng bằng sông Cửu Long</p>", unsafe_allow_html=True)
