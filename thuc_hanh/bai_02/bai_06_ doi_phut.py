t = int(input("Nhập số phút: "))
if t < 0:
    print("Số phút không hợp lệ")
else:
    print(f"Số giờ: {t // 60} giờ : {t % 60} phút")