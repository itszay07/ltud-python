n = int(input("Nhập n (0 - 20): "))
cap = 0
for a in range ( 1, n+1):
    for b in range ( a+1, n +1):
        if a + b == n:
            print(a, b)
            cap = 1

if cap != 1:
    print("Không có")