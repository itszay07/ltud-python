
def tinh_gia_ve(tuoi,gia_goc=80000):
    if tuoi <= 12:
        return gia_goc * 0.5
    elif tuoi <= 60:
        return gia_goc
    else:
        return gia_goc * 0.7
    return int(gia_goc)
tuoi=int(input("Nhập tuổi: "))
gia_moi=int(input("Nhập giá mới: "))
gia_ve=int(tinh_gia_ve(tuoi))
gia_ve_moi=int(tinh_gia_ve(gia_goc=gia_moi, tuoi=tuoi))
print("Giá vé: ",gia_ve)
print("Giá vé mới: ",gia_ve_moi)