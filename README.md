# Chuyển đổi Tọa độ VN-2000 sang WGS84

Script Python chuyển đổi tọa độ VN-2000 từ file Excel sang hệ tọa độ WGS84 và tạo file KML để hiển thị trên Google Earth.

## Dữ liệu đầu vào

File Excel `TOA ĐO RANH DU AN.xlsx` chứa 11 điểm tọa độ ranh giới dự án với cấu trúc:
- Cột A: Số thứ tự điểm
- Cột B: Tọa độ X (Easting) theo hệ VN-2000 Zone 6 (106°E)
- Cột C: Tọa độ Y (Northing) theo hệ VN-2000 Zone 6 (106°E)

## Cài đặt

### 1. Cài đặt Python

Nếu chưa có Python, tải và cài đặt từ [python.org](https://www.python.org/downloads/)

### 2. Cài đặt thư viện

```powershell
cd "c:\Users\PHUONG\OneDrive\Máy tính\AUTO\T1"
pip install -r requirements.txt
```

Hoặc cài đặt từng thư viện:

```powershell
pip install pandas openpyxl pyproj simplekml
```

## Sử dụng

### Chạy script chuyển đổi

```powershell
python convert_vn2000_to_wgs84.py
```

### Kết quả

Script sẽ tạo ra các file:

1. **output.kml** - File KML để mở trong Google Earth
2. **output_converted.xlsx** - Bảng chi tiết tọa độ đã chuyển đổi

### Mở file KML trong Google Earth

1. Tải và cài đặt [Google Earth Pro](https://www.google.com/earth/versions/)
2. Mở Google Earth Pro
3. Chọn **File → Open** và mở file `output.kml`
4. Các điểm ranh giới dự án sẽ hiển thị trên bản đồ với đường nối màu đỏ

## Thông tin kỹ thuật

### Hệ tọa độ

- **Đầu vào**: VN-2000 Zone 6 (meridian 106°E)
  - Projection: Transverse Mercator
  - Central Meridian: 106°E
  - Scale Factor: 0.9999
  - False Easting: 500,000 m
  - False Northing: 0 m

- **Đầu ra**: WGS84 (EPSG:4326)
  - Hệ tọa độ địa lý (Latitude/Longitude)
  - Sử dụng bởi GPS và Google Earth

### Tùy chỉnh

Để thay đổi múi chiếu VN-2000, chỉnh sửa trong file `convert_vn2000_to_wgs84.py`:

```python
vn2000_zone = 6  # Thay đổi thành 3 cho zone 3 (104°45'E)
```

## Cấu trúc file

```
.
├── TOA ĐO RANH DU AN.xlsx          # File Excel đầu vào
├── convert_vn2000_to_wgs84.py      # Script chuyển đổi
├── requirements.txt                 # Danh sách thư viện Python
├── README.md                        # File hướng dẫn này
├── output.kml                       # File KML kết quả (sau khi chạy)
└── output_converted.xlsx            # Bảng tọa độ đã chuyển đổi (sau khi chạy)
```

## Xử lý lỗi

Nếu gặp lỗi khi chạy script:

1. **Lỗi "Python not found"**
   - Đảm bảo Python đã được cài đặt và thêm vào PATH
   - Thử chạy: `python --version` để kiểm tra

2. **Lỗi "No module named ..."**
   - Cài đặt lại thư viện: `pip install -r requirements.txt`

3. **Lỗi đọc file Excel**
   - Kiểm tra file Excel có tồn tại không
   - Đảm bảo file không đang được mở trong Excel

## Liên hệ

Nếu cần hỗ trợ, vui lòng liên hệ hoặc tham khảo tài liệu:
- [PyProj Documentation](https://pyproj4.github.io/pyproj/)
- [SimpleKML Documentation](https://simplekml.readthedocs.io/)
