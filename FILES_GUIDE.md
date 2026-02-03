# 📁 CÁC FILE QUAN TRỌNG

## 🚀 FILE CHÍNH - SỬ DỤNG

### 1. **app_coordinate_converter.py** ⭐
**File Streamlit App - DÙNG FILE NÀY!**

Chạy app web với giao diện:
```powershell
streamlit run app_coordinate_converter.py
```

hoặc:
```powershell
C:\Users\PHUONG\AppData\Local\Programs\Python\Python312\python.exe -m streamlit run app_coordinate_converter.py
```

**Tính năng:**
- Upload Excel / Paste text / Upload hình ảnh (OCR)
- Chuyển đổi VN-2000 → WGS84
- Tải file KML và Excel
- Projection: 108.5°E (108°30') cho Gia Lai

---

### 2. **convert_vn2000_to_wgs84.py** 
**Script command-line (tùy chọn)**

Chạy trực tiếp từ command line:
```powershell
python convert_vn2000_to_wgs84.py
```

Tự động đọc `TOA ĐO RANH DU AN.xlsx` → tạo `output.kml`

---

## 📦 FILE HỖ TRỢ

### **requirements_app.txt**
Dependencies cho Streamlit app. Cài đặt:
```powershell
pip install -r requirements_app.txt
```

### **README_APP.md**
Hướng dẫn chi tiết sử dụng Streamlit app

---

## 📂 FILE DỮ LIỆU

- **TOA ĐO RANH DU AN.xlsx** - File tọa độ đầu vào
- **RANH TRUONG LIEN CAP.kmz** - File KML tham khảo
- **output.kml** - File KML đã chuyển đổi (output)
- **output_converted.xlsx** - Excel đã chuyển đổi (output)

---

## 🗑️ FILE ĐÃ XÓA (test files)

Đã xóa các file test không cần thiết:
- ~~analyze_kml.py~~
- ~~analyze_projection.py~~
- ~~find_match.py~~
- ~~test_correct_projection.py~~
- ~~test_projections.py~~
- ~~read_excel.py~~
- ~~python-installer.exe~~

---

## ✅ TÓM TẮT

**Để sử dụng, chỉ cần:**

1. Chạy Streamlit app:
   ```
   streamlit run app_coordinate_converter.py
   ```

2. Hoặc dùng command-line:
   ```
   python convert_vn2000_to_wgs84.py
   ```

**Projection parameters:**
- **Central Meridian:** 108.5°E (108°30')
- **Thứ tự:** Y, X (Easting, Northing)
- **VN-2000 TM-3**

🎯 **Khuyến nghị:** Dùng **Streamlit app** (file 1) - giao diện đẹp, dễ dùng hơn!
