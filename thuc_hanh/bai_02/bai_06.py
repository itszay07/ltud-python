vnd = 100000
ty_gia = float(input("Nhập tỷ giá (VND/USD): "))

usd = vnd / ty_gia
moc_doi_chieu = 4.00
chenh_lech = usd - moc_doi_chieu

print(f"Quy đổi: {vnd:,} VND = {usd:.2f} USD (Chênh lệch so với 4.00 USD: {chenh_lech:+.2f} USD)")

tuoi = int(input("Nhập tuổi: "))
chieu_cao = float(input("Nhập chiều cao (m): "))

tong_1 = 12 * 1.5
tong_2 = 8 * 2.25

print(f"Tuổi: {tuoi} - Kiểu: {type(tuoi).__name__}")
print(f"Chiều cao: {chieu_cao} - Kiểu: {type(chieu_cao).__name__}")
print(f"Tổng 1 (12 × 1.5): {tong_1:.1f} nghìn đồng")
print(f"Tổng 2 (8 × 2.25): {tong_2:.1f} nghìn đồng")