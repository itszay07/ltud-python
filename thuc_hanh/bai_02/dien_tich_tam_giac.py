day = float(input("Nhập độ dài đáy: "))
cao = float(input("Nhập chiều cao: "))

dien_tich = 0.5 * day * cao
moc_doi_chieu = 20.0
chenh_lech = dien_tich - moc_doi_chieu
bang_moc = dien_tich == moc_doi_chieu

print(f"Diện tích tam giác: {dien_tich:.1f} ({type(dien_tich).__name__})")
print(f"Mốc đối chiếu: {moc_doi_chieu:.1f}")
print(f"Chênh lệch: {chenh_lech:+.1f}")
print(f"Khớp mốc 20.0 (dien_tich == 20.0): {bang_moc}")