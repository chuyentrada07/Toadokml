# 🗺️ App Chuyển Đổi Tọa Độ VN-2000 sang WGS84

Ứng dụng web Streamlit để chuyển đổi tọa độ VN-2000 sang WGS84 và tạo file KML cho Google Earth.

## ✨ Tính Năng

- 📁 Upload file Excel chứa tọa độ VN-2000
- ⚙️ Cấu hình projection parameters (central meridian, coordinate order)
- 🔄 Chuyển đổi tự động sang WGS84
- 📊 Preview dữ liệu và kết quả
- 📥 Tải file KML cho Google Earth
- 📈 Tải file Excel với tọa độ đã chuyển đổi

## 🚀 Cách Chạy App

### Bước 1: Chạy Streamlit

```powershell
cd "c:\Users\PHUONG\OneDrive\Máy tính\AUTO\T1"
C:\Users\PHUONG\AppData\Local\Programs\Python\Python312\python.exe -m streamlit run app_coordinate_converter.py
```

**Hoặc nếu Python đã có trong PATH:**

```powershell
streamlit run app_coordinate_converter.py
```

### Bước 2: Mở trình duyệt

App sẽ tự động mở tại: `http://localhost:8501`

## 📝 Hướng Dẫn Sử Dụng

1. **Upload File Excel**
   - Click nút "Browse files" 
   - Chọn file Excel chứa tọa độ VN-2000

2. **Chọn Cột**
   - Chọn cột tên điểm
   - Chọn cột X (Northing)
   - Chọn cột Y (Easting)

3. **Cấu Hình (Sidebar)**
   - Central Meridian: 108°E (mặc định cho Gia Lai)
   - Thứ tự tọa độ: Y, X (mặc định)
   - Scale Factor: 0.9999
   - False Easting: 500,000m

4. **Chuyển Đổi**
   - Click nút "Chuyển Đổi Tọa Độ"
   - Xem kết quả trong bảng

5. **Tải File**
   - Nhập tên file KML
   - Click "Tạo và Tải KML"
   - Click "Tải File KML" để download
   - Hoặc tải file Excel nếu cần

## 📋 Ví Dụ File Excel

| STT | X          | Y        |
|-----|------------|----------|
| 1   | 1543110.38 | 448534.49|
| 2   | 1543068.48 | 448743.98|
| 3   | 1543090.08 | 448748.30|

## ⚙️ Projection Parameters

### Mặc Định (Phù Hợp Gia Lai)
- **Central Meridian**: 108°E
- **Thứ tự**: Y, X (Easting, Northing)
- **Scale Factor**: 0.9999
- **False Easting**: 500,000m

### Các Tùy Chọn Khác
- 106°E - Khu vực miền Trung phía Bắc
- 107.75°E - Khu vực miền Trung
- 108°E - Khu vực Tây Nguyên (Gia Lai, Kon Tum)

## 🔧 Troubleshooting

**App không chạy:**
```powershell
# Kiểm tra Streamlit đã cài đặt
python -m pip show streamlit

# Cài lại nếu cần
python -m pip install streamlit
```

**Lỗi import:**
```powershell
# Cài đặt tất cả dependencies
python -m pip install -r requirements_app.txt
```

**Port đã được sử dụng:**
```powershell
# Chạy với port khác
streamlit run app_coordinate_converter.py --server.port 8502
```

## 📦 Dependencies

- streamlit
- pandas  
- openpyxl
- pyproj
- simplekml

## 🎯 Tips

- App sẽ tự động detect cột X, Y trong file Excel
- Có thể thay đổi projection parameters ở sidebar
- File KML có thể mở trực tiếp trong Google Earth Pro
- Thứ tự tọa độ Y,X (Easting, Northing) cho kết quả tốt nhất với dữ liệu Gia Lai

## 📞 Hỗ Trợ

Nếu gặp vấn đề, kiểm tra:
1. File Excel có đúng format không
2. Cột X, Y có chứa số không
3. Projection parameters có phù hợp vùng dự án không
