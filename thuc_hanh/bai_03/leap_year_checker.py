nam=int(input("nhap nam:"))
if nam%400==0 or (nam%100 !=0 and nam%4==0):
    print(f"{nam} la nam nhuan")
else:
    print(f"{nam} khong phai la nam nhan")