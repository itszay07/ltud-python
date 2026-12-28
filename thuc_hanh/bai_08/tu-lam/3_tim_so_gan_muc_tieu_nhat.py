m = int(input("Nhập số nguyên m làm mục tiêu: "))
n = int(input("Nhập số nguyên dương n: "))

so_chon = int(input("Chọn số bắt đầu: "))
for i in range ( n -1 ):
    x = int(input(f"Nhap so thu {i+1}: "))
    if abs(x -m ) < abs(so_chon - m):
        so_chon = x

print(so_chon)
print(abs(so_chon - m))