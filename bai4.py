print("--- NHẬP THÔNG TIN BỆNH NHÂN ---")
patient_id = input("Mã bệnh nhân (Ví dụ: BN999): ")
temperature_str = input("Nhiệt độ cơ thể (Ví dụ: 37.5): ")
heart_rate_str = input("Nhịp tim (Ví dụ: 85): ")

temperature = float(temperature_str)
heart_rate = int(heart_rate_str)

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân: {patient_id}")
    
print(f"Nhiệt độ cơ thể: {temperature} độ C")
print(f"=> Kiểu dữ liệu hệ thống ghi nhận: {type(temperature)}")
    
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f"=> Kiểu dữ liệu hệ thống ghi nhận: {type(heart_rate)}")
    
print("-----------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")