so_trang = int(input("Nhập số trang: "))
don_gia_nghin = float(input("Nhập đơn giá (nghìn đồng/trang): "))

tong_tien_nghin = so_trang * don_gia_nghin

print(f"Tổng tiền: {tong_tien_nghin:,.3f} nghìn đồng")