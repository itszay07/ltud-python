
n = int(input("nhap nhiet do C: ")) 
do_f = map(lambda c: c*9 / 5+32, range(0, n*5,5))
for stt, f in enumerate(do_f, start=1):
    print(stt, f)