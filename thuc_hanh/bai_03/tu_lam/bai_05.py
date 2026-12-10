tien_hang = int(input())

phi_ship = 0 if tien_hang >= 200000 else 15000
tong_tien = tien_hang + phi_ship

print(phi_ship)
print(tong_tien)