import math

laSoThanThien = lambda n:math.gcd(n, int(str(n)[::-1])) == 1
num = int(input("Nhập vào số nguyên n: "))
if laSoThanThien(num):
    print(f"{num} là số thân thiện (True)")
else:
    print(f"{num} không phải là số thân thiện (False)")
    
laSoChinhPhuong = lambda n:math.isqrt(n) **2 ==n if n >= 0 else False
num = int(input("Nhập vào số nguyên n: "))
if laSoChinhPhuong(num):
    print(f"{num} là số chính phương (True)")
else:
    print(f"{num} không phải là số chính phương (False)")


laSoDongNhatAll = lambda k: k>0 and all(char == str(k)[0] for char in str(k))
num = int(input("Nhập vào số nguyên n: "))
if laSoDongNhatAll(num):
    print(f"{num} là số đồng nhất (True)")
else:
    print(f"{num} không phải là số đồng nhất (False)")

laSoDongNhatAny = lambda k: k > 0 and not any(char != str(k)[0] for char in str(k))
num = int(input("Nhập vào số nguyên n: "))
if laSoDongNhatAll(num):
    print(f"{num} là số đồng nhất (True)")
else:
    print(f"{num} không phải là số đồng nhất (False)")
    
laSoHoanThien = lambda n: n > 1 and sum(i for i in range(1, n) if n % i == 0) == n
num = int(input("Nhập vào số nguyên n: "))
if laSoDongNhatAll(num):
    print(f"{num} là số hoàn thiện (True)")
else:
    print(f"{num} không phải là số Hoàn thiện (False)")