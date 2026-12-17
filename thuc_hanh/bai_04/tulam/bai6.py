try:
    a = float(input().strip())
    b = float(input().strip())
    c = float(input().strip())

    hop_le = (
        a > 0
        and b > 0
        and c > 0
        and (a + b > c)
        and (a + c > b)
        and (b + c > a)
    )

    if not hop_le:
        print("Không hợp lệ")
    elif a == b == c:
        print("Đều")
    else:
        canh_sap_xep = sorted([a, b, c])
        x, y, z = canh_sap_xep[0], canh_sap_xep[1], canh_sap_xep[2]
        vuong = abs((x * x + y * y) - (z * z)) < 0.0001
        can = (a == b) or (b == c) or (a == c)

        if vuong and can:
            print("Vuông cân")
        elif vuong:
            print("Vuông")
        elif can:
            print("Cân")
        else:
            print("Thường")
except ValueError:
    print("Cần nhập số")