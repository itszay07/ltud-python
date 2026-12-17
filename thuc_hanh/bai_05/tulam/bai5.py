import random


def may_chon():
    return random.choice(["búa", "kéo", "bao"])


def kq(may, nguoi):
    if may == nguoi:
        return "Hòa"
    elif (
        (may == "búa" and nguoi == "kéo")
        or (may == "kéo" and nguoi == "bao")
        or (may == "bao" and nguoi == "búa")
    ):
        return "Bạn thua"
    else:
        return "Bạn thắng"


lua_chon = input("Nhập lựa chọn của bạn (búa, kéo, bao): ").lower()
if lua_chon not in ["búa", "kéo", "bao"]:
    print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
else:
    may = may_chon()
    print(f"Bạn chọn: {lua_chon}")
    print(f"Máy chọn: {may}")
    print(kq(may, lua_chon))