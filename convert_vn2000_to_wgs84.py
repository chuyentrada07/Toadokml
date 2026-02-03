#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script chuyển đổi tọa độ VN-2000 sang WGS84 và tạo file KML cho Google Earth
"""

import pandas as pd
from pyproj import Transformer
import simplekml
import sys
import os

# Fix encoding for Windows console
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def convert_vn2000_to_wgs84(excel_file, output_kml_file, zone=6):
    """
    Chuyển đổi tọa độ VN-2000 từ file Excel sang WGS84 và tạo file KML
    
    Parameters:
    -----------
    excel_file : str
        Đường dẫn file Excel chứa tọa độ VN-2000
    output_kml_file : str
        Đường dẫn file KML đầu ra
    zone : int
        Múi chiếu VN-2000 (3, 6, hoặc tùy chọn khác)
        Zone 6 = 106°E (mặc định)
        Zone 3 = 104°45'E
    """
    
    print(f"Đang đọc file Excel: {excel_file}")
    
    # Đọc file Excel
    try:
        df = pd.read_excel(excel_file)
    except Exception as e:
        print(f"Lỗi khi đọc file Excel: {e}")
        return
    
    print(f"Đã đọc {len(df)} điểm tọa độ")
    print(f"\nCác cột trong file: {df.columns.tolist()}")
    print(f"\nDữ liệu mẫu:")
    print(df.head())
    
    # Xác định tên cột (tự động phát hiện)
    # Cột đầu tiên là số thứ tự hoặc tên điểm
    # Cột thứ hai và thứ ba là X, Y (hoặc E, N)
    col_names = df.columns.tolist()
    
    if len(col_names) < 3:
        print("Lỗi: File Excel cần ít nhất 3 cột (Tên điểm, X, Y)")
        return
    
    point_col = col_names[0]
    x_col = col_names[1]
    y_col = col_names[2]
    
    print(f"\nSử dụng cột:")
    print(f"  - Điểm: {point_col}")
    print(f"  - X (Easting): {x_col}")
    print(f"  - Y (Northing): {y_col}")
    
    # Định nghĩa hệ tọa độ VN-2000
    # zone parameter là kinh tuyến trục (lon_0)
    # Ví dụ: 106, 107.75, 108, 108.5 (108°30')
    
    lon_0 = zone  # Sử dụng zone parameter làm kinh tuyến trục
    vn2000_proj = f"+proj=tmerc +lat_0=0 +lon_0={lon_0} +k=0.9999 +x_0=500000 +y_0=0 +ellps=WGS84 +towgs84=-191.90441429,-39.30318279,-111.45032835,-0.00928836,0.01975479,-0.00427372,0.252906278 +units=m +no_defs"
    
    wgs84_proj = "EPSG:4326"  # WGS84 (latitude, longitude)
    
    print(f"\nĐang chuyển đổi tọa độ từ VN-2000 Zone {zone} sang WGS84...")
    
    # Tạo transformer để chuyển đổi tọa độ
    transformer = Transformer.from_crs(vn2000_proj, wgs84_proj, always_xy=True)
    
    # Tạo file KML
    kml = simplekml.Kml()
    
    # Danh sách để lưu tọa độ đã chuyển đổi
    converted_coords = []
    
    # Chuyển đổi từng điểm
    for idx, row in df.iterrows():
        try:
            point_name = str(row[point_col])
            x_vn2000 = float(row[x_col])  # X = Northing trong VN-2000
            y_vn2000 = float(row[y_col])  # Y = Easting trong VN-2000
            
            # QUAN TRỌNG: VN-2000 sử dụng X=Northing, Y=Easting
            # Nhưng transformer.transform cần (Easting, Northing)
            # Nên ta truyền (Y, X) thay vì (X, Y)
            lon, lat = transformer.transform(y_vn2000, x_vn2000)
            
            converted_coords.append({
                'Point': point_name,
                'X_VN2000': x_vn2000,
                'Y_VN2000': y_vn2000,
                'Longitude': lon,
                'Latitude': lat
            })
            
            # Thêm điểm vào KML
            pnt = kml.newpoint(name=f"Điểm {point_name}")
            pnt.coords = [(lon, lat)]
            pnt.description = f"VN-2000: X={x_vn2000:.4f}, Y={y_vn2000:.4f}\nWGS84: Lon={lon:.8f}, Lat={lat:.8f}"
            pnt.style.iconstyle.icon.href = 'http://maps.google.com/mapfiles/kml/paddle/red-circle.png'
            
        except Exception as e:
            print(f"Lỗi khi chuyển đổi điểm {idx+1}: {e}")
    
    # Vẽ đường nối các điểm
    if len(converted_coords) > 1:
        linestring = kml.newlinestring(name="Ranh giới dự án")
        # Tạo list tọa độ và đóng đường (nối điểm cuối với điểm đầu)
        coords_list = [(c['Longitude'], c['Latitude']) for c in converted_coords]
        coords_list.append((converted_coords[0]['Longitude'], converted_coords[0]['Latitude']))
        linestring.coords = coords_list
        linestring.style.linestyle.color = simplekml.Color.red
        linestring.style.linestyle.width = 3
        linestring.style.polystyle.color = simplekml.Color.changealphaint(100, simplekml.Color.red)
    
    # Lưu file KML
    kml.save(output_kml_file)
    print(f"\n✓ Đã tạo file KML: {output_kml_file}")
    
    # In bảng kết quả
    print(f"\n{'='*80}")
    print("KẾT QUẢ CHUYỂN ĐỔI TỌA ĐỘ")
    print(f"{'='*80}")
    print(f"{'Điểm':<8} {'X (VN-2000)':<15} {'Y (VN-2000)':<15} {'Kinh độ':<12} {'Vĩ độ':<12}")
    print(f"{'-'*80}")
    for coord in converted_coords:
        print(f"{coord['Point']:<8} {coord['X_VN2000']:<15.4f} {coord['Y_VN2000']:<15.4f} {coord['Longitude']:<12.8f} {coord['Latitude']:<12.8f}")
    print(f"{'='*80}")
    
    # Lưu kết quả ra file Excel
    output_excel = output_kml_file.replace('.kml', '_converted.xlsx')
    df_result = pd.DataFrame(converted_coords)
    df_result.to_excel(output_excel, index=False)
    print(f"\n✓ Đã lưu bảng chuyển đổi: {output_excel}")
    
    print(f"\n✓ Hoàn thành! Mở file {output_kml_file} bằng Google Earth để xem kết quả.")


if __name__ == "__main__":
    # Cấu hình
    excel_input = "TOA ĐO RANH DU AN.xlsx"
    kml_output = "output.kml"
    vn2000_zone = 108.5  # QUAN TRỌNG: 108.5°E = 108°30' (TM-3) cho Gia Lai
    
    # Chạy chuyển đổi
    convert_vn2000_to_wgs84(excel_input, kml_output, zone=vn2000_zone)
