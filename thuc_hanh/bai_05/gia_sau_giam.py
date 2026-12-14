def giam_gia(gia,phantram):
    if (gia < 0 or not 0<= phantram<=100):
         return None
    return gia*(1-phantram/100)
gia=float(input())
phantram=float(input())
kq=giam_gia(gia,phantram)
if giam_gia is None:
     print("kho hop le")
print(f"gia sau khi giam la {kq}")