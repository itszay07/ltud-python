so_vo = int(input("Nhập số quyển vở: "))
suc_chua = int(input("Nhập sức chứa mỗi thùng: "))
if so_vo < 0 or suc_chua <= 0:
    print("Số vở hoặc sức chứa không hợp lệ")
else:
    so_thung_day = so_vo // suc_chua
    vo_le = so_vo % suc_chua
    can_them_thung = vo_le > 0
    print(f"Số thùng đầy: {so_thung_day}")
    print(f"Số vở lẻ: {vo_le}")
    print(f"Cần thêm thùng: {can_them_thung}")
