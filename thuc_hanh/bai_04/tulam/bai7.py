la_thanh_vien = input().strip() == "True"
da_tra_phi = input().strip() == "True"
la_quan_tri = input().strip() == "True"

if (la_thanh_vien and da_tra_phi) or la_quan_tri:
    print("Truy cập được phép")
else:
    print("Không được phép truy cập")