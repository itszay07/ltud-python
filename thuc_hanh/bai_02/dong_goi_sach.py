tong_sach = int(input("Nhập tổng số sách: "))
suc_chua = int(input("Nhập sức chứa mỗi thùng: "))

so_thung_day = tong_sach // suc_chua
sach_le = tong_sach % suc_chua
can_them_thung = sach_le > 0
print(sach_le > 0 and so_thung_day > 0)
print(f"Số thùng đầy: {so_thung_day}")
print(f"Số sách lẻ: {sach_le}")
print(f"Cần thêm thùng: {can_them_thung}")