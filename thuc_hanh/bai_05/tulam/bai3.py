def phan_tich_lo_hang(tong_so,so_loi):
    if tong_so >0:
        if so_loi > 0 and so_loi < tong_so:
            so_dat = tong_so - so_loi
            ti_le_loi = (so_loi / tong_so) * 100
            dat_yeu_cau = "Đạt yêu cầu" if ti_le_loi <= 5 else "Không đạt yêu cầu"
            return so_dat, ti_le_loi, dat_yeu_cau
tong_so=int(input("Nhập tổng số sản phẩm: "))
so_loi=int(input("Nhập số sản phẩm lỗi: "))
so_dat, ti_le_loi, dat_yeu_cau = phan_tich_lo_hang(tong_so, so_loi)
print("Số sản phẩm đạt: ", so_dat)
print("Tỷ lệ lỗi: ", f"{ti_le_loi:.2f}%", )
print(dat_yeu_cau)