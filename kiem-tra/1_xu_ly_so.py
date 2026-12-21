try:
    n = int(input())
except ValueError:
    print("Du lieu khong hop le")
else:
    if not (100 <= n <= 999):
        print("Du lieu khong hop le")
    else:
        
        tram = n // 100
        chuc = (n // 10) % 10
        don_vi = n % 10

        so_dao_nguoc = don_vi * 100 + chuc * 10 + tram
        tong_chu_so = tram + chuc + don_vi

        print(so_dao_nguoc)
        print(tong_chu_so)

      
        print(n == so_dao_nguoc)

  
        print(tram**3 + chuc**3 + don_vi**3 == n)