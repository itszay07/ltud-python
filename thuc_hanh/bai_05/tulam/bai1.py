def tinh_diem_trung_binh(diem_1,diem_2,diem_3):
    return (diem_1 + diem_2 + diem_3) / 3
def du_dieu_kien(diem_1,diem_2,diem_3):
    dtb=tinh_diem_trung_binh(diem_1,diem_2,diem_3) 
    if dtb >= 5 and diem_1 >= 3 and diem_1 <= 10 and diem_2 >= 3 and diem_2 <= 10 and diem_3 >= 3 and diem_3 <= 10:
        return True
    else:
        return False
d1=float(input("Nhập điểm môn 1: "))
d2=float(input("Nhập điểm môn 2: "))
d3=float(input("Nhập điểm môn 3: "))
dtb=tinh_diem_trung_binh(d1,d2,d3)
dat=du_dieu_kien(d1,d2,d3)
print("Điểm trung bình: ",dtb)
print("Đạt " if dat else "Không đạt điều kiện")