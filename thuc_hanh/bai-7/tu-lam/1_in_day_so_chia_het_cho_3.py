n = int(input())
if n < 3:
    print("Khong co")
else:
    for i in range(3, n + 1, 3):
        if i > 3:
            print(" ", end="")
        print(i, end="")
    print()