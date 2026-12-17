try:
    a = float(input().strip())
    b = float(input().strip())
    c = float(input().strip())

    if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
        print("Hợp lệ")
    else:
        print("Không hợp lệ")
except ValueError:
    print("Cần nhập số")