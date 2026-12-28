n = int(input("Nhập n: "))

tong = 0
i = 1

while i <= n:
    tong += i * i
    i += 1

print("Tổng bình phương là:", tong)