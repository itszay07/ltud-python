import math


def la_so_chinh_phuong(n):
    if n < 0:
        return False
    can = math.isqrt(n)
    return can * can == n


def la_so_nguyen_to(n):
    if n < 2 or n > 100:
        return False
    if n in (2, 3, 5, 7):
        return True
    if n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0:
        return False
    return True


if __name__ == "__main__":
    n = int(input())
    print(la_so_chinh_phuong(n))
    print(la_so_nguyen_to(n))