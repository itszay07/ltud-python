so_tien = float(input("Số tiền ban đầu: "))
tien_gui_them = float(input("Tiền gửi thêm mỗi tháng: "))
lai_suat = float(input("Lãi suất (%/tháng): "))
so_thang = int(input("Số tháng gửi: "))

thang = 1

while thang <= so_thang:
    so_tien += so_tien * lai_suat / 100
    so_tien += tien_gui_them

    print(f"Tháng {thang}: {so_tien:.2f} đồng")
    thang += 1

print(f"Tổng tiền sau {so_thang} tháng: {so_tien:.2f} đồng")