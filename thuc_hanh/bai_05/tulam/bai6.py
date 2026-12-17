import random
def tao_cau_hoi(can_duoi =1,can_tren = 20):
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    phep_tinh = a+b
    return a,b,phep_tinh
def cham_cau_tra_loi(tra_loi, dap_an,diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    else:
        return 0

a,b,dap_an = tao_cau_hoi()
print(f"Câu hỏi: {a} + {b} = ?")
tra_loi = int(input("Nhập câu trả lời của bạn: "))
diem = cham_cau_tra_loi(tra_loi, dap_an)
if diem > 0:
    print(f"Chúc mừng bạn đã trả lời đúng! Bạn được {diem} điểm.")