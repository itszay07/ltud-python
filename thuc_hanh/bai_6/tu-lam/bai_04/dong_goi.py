import math

SUC_CHUA_MAC_DINH = 6


def tinh_dong_goi(so_banh, suc_chua=SUC_CHUA_MAC_DINH):
    so_hop = math.ceil(so_banh / suc_chua)
    cho_trong = so_hop * suc_chua - so_banh
    return so_hop, cho_trong


if __name__ == "__main__":
    so_hop, cho_trong = tinh_dong_goi(14)
    print(so_hop)
    print(cho_trong)
