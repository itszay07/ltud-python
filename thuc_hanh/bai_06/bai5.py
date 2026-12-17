DON_GIA_MAC_DINH = 500


def tinh_tien_in(so_trang, don_gia=DON_GIA_MAC_DINH):
    """Trả về tiền in theo số trang và đơn giá."""
    return so_trang * don_gia


def tinh_thanh_toan(so_trang, don_gia=DON_GIA_MAC_DINH, phi_dong_gay=10000):
    """Trả về tiền in và tổng tiền sau phí đóng gáy."""
    tien_in = tinh_tien_in(so_trang, don_gia)
    return tien_in, tien_in + phi_dong_gay

from tien_in import tinh_thanh_toan, DON_GIA_MAC_DINH

tien, tong = tinh_thanh_toan(20)
print(DON_GIA_MAC_DINH)
print(tien)
print(tong)