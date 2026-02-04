import pandas as pd
import numpy as np
import random

# Số lượng mẫu dữ liệu muốn tạo
NUM_SAMPLES = 2000

data = []

for _ in range(NUM_SAMPLES):
    # 1. Sinh ngẫu nhiên điều kiện môi trường (Bức xạ & Nhiệt độ)
    # Bức xạ từ 200 đến 1000 W/m2 (Ban ngày)
    irradiance = random.uniform(200, 1000) 
    # Nhiệt độ từ 20 đến 45 độ C
    temperature = random.uniform(20, 45)     

    # Các thông số lý tưởng (giả định) của tấm pin
    # Dòng điện tỷ lệ thuận với bức xạ
    ideal_current = (irradiance / 1000) * 10  # Max 10A tại 1000W/m2
    # Điện áp giảm nhẹ khi nhiệt độ tăng
    ideal_voltage = 40 - (temperature - 25) * 0.1 # Max 40V, giảm 0.1V mỗi độ tăng

    # Chọn ngẫu nhiên trạng thái (Label) để sinh dữ liệu V, I tương ứng
    label_type = np.random.choice(['binh_thuong', 'bui_ban', 'che_khuat', 'loi_thiet_bi'])

    if label_type == 'binh_thuong':
        # Trạng thái bình thường: V và I sát với lý thuyết (+- nhiễu nhỏ)
        voltage = ideal_voltage * random.uniform(0.95, 1.05)
        current = ideal_current * random.uniform(0.95, 1.05)
    
    elif label_type == 'bui_ban':
        # Bụi bẩn: Dòng điện (I) giảm khoảng 10-20% do cản sáng, Áp (V) giảm rất ít
        voltage = ideal_voltage * random.uniform(0.90, 0.98)
        current = ideal_current * random.uniform(0.80, 0.90) 

    elif label_type == 'che_khuat':
        # Che khuất (Shading): Dòng điện giảm mạnh hoặc Điện áp giảm mạnh (do diode kích hoạt)
        # Giả lập dòng giảm mạnh 40-60%
        voltage = ideal_voltage * random.uniform(0.85, 0.95)
        current = ideal_current * random.uniform(0.40, 0.60)

    elif label_type == 'loi_thiet_bi':
        # Lỗi thiết bị: Giá trị rớt thê thảm hoặc bằng 0
        voltage = ideal_voltage * random.uniform(0.0, 0.2)
        current = ideal_current * random.uniform(0.0, 0.2)

    # Thêm vào danh sách (làm tròn 2 chữ số thập phân)
    data.append([
        round(irradiance, 2), 
        round(temperature, 2), 
        round(voltage, 2), 
        round(current, 2), 
        label_type
    ])

# Tạo DataFrame và lưu ra CSV
df = pd.DataFrame(data, columns=['buc_xa', 'nhiet_do', 'dien_ap', 'dong_dien', 'label'])
df.to_csv('solar_data.csv', index=False)

print("Đã tạo xong file solar_data.csv với 2000 dòng dữ liệu!")
print(df.head())