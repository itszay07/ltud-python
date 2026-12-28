a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))

x = max(a, b)

while x % a != 0 or x % b != 0:
    x += 1

print("Bội chung nhỏ nhất là:", x)