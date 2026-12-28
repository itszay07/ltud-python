tong = 0
dem = 0

while True:
    diem = float(input("Nhập điểm (nhập -1 để dừng): "))

    if diem == -1:
        break

    tong += diem
    dem += 1

if dem > 0:
    trung_binh = tong / dem
    print("Số lượng điểm:", dem)
    print("Tổng điểm:", tong)
    print("Điểm trung bình:", round(trung_binh, 2))
else:
    print("Chưa có điểm nào được nhập.")