#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Streamlit App: Chuyển đổi Tọa độ VN-2000 sang WGS84
"""

import streamlit as st
import pandas as pd
from pyproj import Transformer
import simplekml
import io
import re
from PIL import Image
import base64

# Page config
st.set_page_config(
    page_title="VN-2000 to WGS84 Converter",
    page_icon="🗺️",
    layout="wide"
)

# Title
st.title("🗺️ Chuyển Đổi Tọa Độ VN-2000 sang WGS84")

# Sidebar configuration
st.sidebar.header("⚙️ Cấu Hình")

# OpenAI API Key
openai_api_key = st.sidebar.text_input(
    "🔑 OpenAI API Key (OCR)",
    type="password",
    help="API key từ platform.openai.com"
)

if openai_api_key:
    st.sidebar.success("✅ API Key OK")

st.sidebar.markdown("---")

central_meridian = st.sidebar.selectbox(
    "Kinh tuyến trục (Central Meridian)",
    options=[105.0, 105.75, 106.0, 107.0, 107.25, 107.75, 108.0, 108.5, 109.0],
    index=7,  # 108.5°E mặc định
    help="""Chọn kinh tuyến trục theo khu vực:
    
• 105°00' (105.0): Điện Biên, Lai Châu
• 105°45' (105.75): Hà Nội, Vĩnh Phúc
• 106°00' (106.0): Hải Phòng, Quảng Ninh
• 107°00' (107.0): Nghệ An, Hà Tĩnh
• 107°15' (107.25): Quảng Bình
• 107°45' (107.75): Quảng Trị, Thừa Thiên Huế
• 108°00' (108.0): Đà Nẵng, Quảng Nam
• 108°30' (108.5): Gia Lai, Kon Tum, Đắk Lắk
• 109°00' (109.0): Bình Định, Phú Yên, Khánh Hòa
    """
)

coord_order = st.sidebar.radio(
    "Thứ tự",
    options=["Y, X (Easting, Northing)", "X, Y (Northing, Easting)"],
    index=0
)

# ✅ (A) Khởi tạo df trong session_state
if "df" not in st.session_state:
    st.session_state["df"] = None

# OCR Function
def extract_with_openai(image, api_key):
    try:
        from openai import OpenAI
        buffered = io.BytesIO()
        image.save(buffered, format="PNG")
        img_b64 = base64.b64encode(buffered.getvalue()).decode()
        
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": """Đây là ảnh bảng tọa độ VN-2000. Hãy đọc và trích xuất TẤT CẢ các cặp tọa độ X và Y từ bảng.

Trả về theo format đơn giản, mỗi dòng một cặp tọa độ:
STT X Y
1 1481258.821 442119.427
2 1481315.700 442077.274

LƯU Ý:
- Chỉ trích xuất các SỐ tọa độ X và Y
- Bỏ qua tiêu đề bảng
- Giữ nguyên định dạng số (có thể có dấu chấm thập phân)
- Mỗi dòng một điểm
- Không thêm text giải thích"""
                    },
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/png;base64,{img_b64}"}
                    }
                ]
            }],
            max_tokens=2000,
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        raise Exception(f"Lỗi OpenAI: {str(e)}")

# Input tabs
tab1, tab2, tab3 = st.tabs(["📁 Excel", "📝 Text", "🖼️ Hình Ảnh"])

# ✅ (A) Lưu df vào session_state trong mỗi tab
with tab1:
    uploaded_file = st.file_uploader("Chọn file Excel", type=['xlsx', 'xls'], key="excel_uploader")
    if uploaded_file:
        try:
            st.session_state["df"] = pd.read_excel(uploaded_file)
            st.success(f"✅ {len(st.session_state['df'])} điểm")
        except Exception as e:
            st.error(f"❌ {e}")

with tab2:
    text_input = st.text_area("Paste tọa độ (STT X Y)", height=200, 
                               placeholder="1 1543110.3791 448534.4850")
    if text_input.strip():
        try:
            data = []
            for idx, line in enumerate(text_input.strip().split('\n'), 1):
                if not line.strip():
                    continue
                parts = re.split(r'[\t,\s]+', line.strip())
                parts = [p for p in parts if p]
                if len(parts) == 2:
                    data.append({'STT': idx, 'X': float(parts[0]), 'Y': float(parts[1])})
                elif len(parts) >= 3:
                    data.append({'STT': parts[0], 'X': float(parts[1]), 'Y': float(parts[2])})
            if data:
                st.session_state["df"] = pd.DataFrame(data)
                st.success(f"✅ {len(st.session_state['df'])} điểm")
        except Exception as e:
            st.error(f"❌ {e}")

with tab3:
    uploaded_img = st.file_uploader("Chọn ảnh", type=['png', 'jpg', 'jpeg'], key="img_uploader")
    if uploaded_img:
        image = Image.open(uploaded_img)
        st.image(image, width=400)
        if st.button("🔍 Trích xuất", type="primary"):
            if not openai_api_key:
                st.error("❌ Cần API key!")
            else:
                with st.spinner("Đang đọc..."):
                    try:
                        text = extract_with_openai(image, openai_api_key)
                        st.text_area("Kết quả:", text, height=150, key="ocr_result")
                        
                        # Parse - cải thiện xử lý encoding
                        data = []
                        for line in text.strip().split('\n'):
                            # Clean line - xóa ký tự đặc biệt
                            line = line.strip()
                            
                            # Skip header lines hoặc dòng trống
                            if not line or 'STT' in line or 'Tên' in line or 'điểm' in line or 'X (m)' in line or 'Y (m)' in line:
                                continue
                            
                            # Thay thế dấu phẩy thành dấu chấm
                            line = line.replace(',', '.')
                            
                            # Tách các phần (số STT, X, Y)
                            parts = re.split(r'[\t\s]+', line)
                            parts = [p.strip() for p in parts if p.strip()]
                            
                            # Chỉ lấy các phần là số
                            numbers = []
                            for p in parts:
                                try:
                                    # Thử convert sang float
                                    num = float(p)
                                    numbers.append(num)
                                except:
                                    # Bỏ qua nếu không phải số
                                    continue
                            
                            # Nếu có ít nhất 2 số (X và Y)
                            if len(numbers) >= 2:
                                # Lấy 2 số cuối làm X và Y
                                x_val = numbers[-2]
                                y_val = numbers[-1]
                                data.append({
                                    'STT': len(data) + 1,
                                    'X': x_val,
                                    'Y': y_val
                                })
                        
                        if data:
                            st.session_state["df"] = pd.DataFrame(data)
                            st.success(f"✅ {len(st.session_state['df'])} điểm")
                            st.rerun()
                        else:
                            st.warning("⚠️ Không tìm thấy tọa độ hợp lệ. Vui lòng kiểm tra ảnh.")
                            
                    except Exception as e:
                        st.error(f"❌ Lỗi: {str(e)}")

# ✅ Lấy df từ session_state
df = st.session_state.get("df")

# MAIN CONVERSION SECTION - chỉ hiện khi có df
if df is not None:
    st.markdown("---")
    st.subheader("📊 Dữ Liệu")
    st.dataframe(df, use_container_width=True)
    
    # Column select
    col1, col2, col3 = st.columns(3)
    with col1:
        name_col = st.selectbox("Cột tên", df.columns, 0)
    with col2:
        x_col = st.selectbox("Cột X", df.columns, min(1, len(df.columns)-1))
    with col3:
        y_col = st.selectbox("Cột Y", df.columns, min(2, len(df.columns)-1))
    
    # CONVERT
    if st.button("🔄 CHUYỂN ĐỔI", type="primary", use_container_width=True):
        with st.spinner("Converting..."):
            # VN-2000 projection với đầy đủ tham số towgs84 (QUAN TRỌNG cho độ chính xác!)
            proj = f"+proj=tmerc +lat_0=0 +lon_0={central_meridian} +k=0.9999 +x_0=500000 +y_0=0 +ellps=WGS84 +towgs84=-191.90441429,-39.30318279,-111.45032835,-0.00928836,0.01975479,-0.00427372,0.252906278 +units=m +no_defs"
            transformer = Transformer.from_crs(proj, "EPSG:4326", always_xy=True)
            
            results = []
            for _, row in df.iterrows():
                try:
                    name = str(row[name_col])
                    x = float(row[x_col])
                    y = float(row[y_col])
                    
                    if "Y, X" in coord_order:
                        lon, lat = transformer.transform(y, x)
                    else:
                        lon, lat = transformer.transform(x, y)
                    
                    results.append({
                        'Điểm': name,
                        'X_VN2000': x,
                        'Y_VN2000': y,
                        'Longitude': lon,
                        'Latitude': lat
                    })
                except Exception as e:
                    st.error(f"Lỗi: {e}")
            
            # Save to session_state
            st.session_state['converted'] = pd.DataFrame(results)
            st.session_state['coords'] = results
            
            # --- BUILD KML BYTES VÀ EXCEL BYTES NGAY SAU KHI CONVERT ---
            coords = results
            
            # Create KML
            kml = simplekml.Kml()
            for c in coords:
                p = kml.newpoint(name=f"Điểm {c['Điểm']}")
                p.coords = [(c['Longitude'], c['Latitude'])]
                p.description = f"X={c['X_VN2000']:.2f}, Y={c['Y_VN2000']:.2f}"
            
            # Add LineString
            if len(coords) > 1:
                ls = kml.newlinestring(name="Ranh giới")
                # Tạo list đầy đủ trước khi gán
                coords_list = [(c['Longitude'], c['Latitude']) for c in coords]
                coords_list.append((coords[0]['Longitude'], coords[0]['Latitude']))  # Đóng vòng
                ls.coords = coords_list
                ls.style.linestyle.color = simplekml.Color.red
                ls.style.linestyle.width = 3
            
            # Add Polygon (vùng ranh)
            if len(coords) > 2:
                pol = kml.newpolygon(name="Vùng ranh")
                # Tạo list đầy đủ bao gồm điểm đầu ở cuối
                polygon_coords = [(c['Longitude'], c['Latitude']) for c in coords]
                polygon_coords.append((coords[0]['Longitude'], coords[0]['Latitude']))  # Đóng vòng
                pol.outerboundaryis = polygon_coords
                pol.style.linestyle.color = simplekml.Color.red
                pol.style.linestyle.width = 2
                pol.style.polystyle.color = simplekml.Color.changealphaint(100, simplekml.Color.red)
            
            # Save KML bytes to session_state
            st.session_state['kml_bytes'] = kml.kml().encode('utf-8')
            
            # Save Excel bytes to session_state
            excel_buf = io.BytesIO()
            st.session_state['converted'].to_excel(excel_buf, index=False, engine='openpyxl')
            excel_buf.seek(0)
            st.session_state['excel_bytes'] = excel_buf.getvalue()
            
            st.success(f"✅ Đã chuyển đổi {len(results)} điểm!")
            
            # ✅ Thêm rerun để UI nhảy xuống kết quả ngay
            st.rerun()

# ✅ (B) KẾT QUẢ + TẢI FILE - RA NGOÀI if df is not None
# Chỉ phụ thuộc vào session_state, không phụ thuộc df
if st.session_state.get('kml_bytes') and st.session_state.get('excel_bytes'):
    st.markdown("---")
    st.subheader("📈 KẾT QUẢ")
    st.dataframe(st.session_state['converted'], use_container_width=True)
    
    # Stats
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Điểm", len(st.session_state['converted']))
    c2.metric("Lon TB", f"{st.session_state['converted']['Longitude'].mean():.6f}")
    c3.metric("Lat TB", f"{st.session_state['converted']['Latitude'].mean():.6f}")
    c4.metric("Proj", f"{central_meridian}°E")
    
    st.markdown("---")
    st.subheader("📥 TẢI FILE")
    
    # Filename input
    fname = st.text_input("Tên file", "coordinates", key="fname")
    
    # DOWNLOAD BUTTONS với key để tránh duplicate widget
    col_a, col_b = st.columns(2)
    with col_a:
        st.download_button(
            "🗺️ **TẢI KML**",
            data=st.session_state['kml_bytes'],
            file_name=f"{fname}.kml",
            mime="application/vnd.google-earth.kml+xml",
            use_container_width=True,
            key="download_kml"
        )
    with col_b:
        st.download_button(
            "📊 **TẢI EXCEL**",
            data=st.session_state['excel_bytes'],
            file_name=f"{fname}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
            key="download_excel"
        )
    
    st.success("✅ **SẴN SÀNG TẢI VỀ!**")

# Footer
st.markdown("---")
st.caption("🗺️ VN-2000 to WGS84 Converter")
