import math

laSoThanThien = lambda n:math.gcd(n, int(str(n)[::-1])) == 1
num = int(input("Nhập vào số nguyên check số hoàn thiện: "))
if laSoThanThien(num):
    print(f"{num} là số thân thiện (True)")
else:
    print(f"{num} không phải là số thân thiện (False)")
    
laSoChinhPhuong = lambda n:math.isqrt(n) **2 ==n if n >= 0 else False
num = int(input("Nhập vào số nguyên check số chính phương: "))
if laSoChinhPhuong(num):
    print(f"{num} là số chính phương (True)")
else:
    print(f"{num} không phải là số chính phương (False)")


laSoDongNhatAll = lambda k: k>0 and all(char == str(k)[0] for char in str(k))
num = int(input("Nhập vào số nguyên check số đồng nhất cách all: "))
if laSoDongNhatAll(num):
    print(f"{num} là số đồng nhất (True)")
else:
    print(f"{num} không phải là số đồng nhất (False)")

laSoDongNhatAny = lambda k: k > 0 and not any(char != str(k)[0] for char in str(k))
num = int(input("Nhập vào số nguyên check là số đồng nhất cách any: "))
if laSoDongNhatAny(num):
    print(f"{num} là số đồng nhất (True)")
else:
    print(f"{num} không phải là số đồng nhất (False)")
    
laSoHoanThien = lambda n: n > 1 and sum(i for i in range(1, n) if n % i == 0) == n
num = int(input("Nhập vào số nguyên check số hoàn thiện: "))
if laSoHoanThien(num):
    print(f"{num} là số hoàn thiện (True)")
else:
    print(f"{num} không phải là số Hoàn thiện (False)")
    
laSoPhongPhu = lambda n: n > 1 and sum(i for i in range(1, n) if n % i == 0) > n
num = int(input("Nhập vào số nguyên check số phong phú: "))
if laSoPhongPhu(num):
    print(f"{num} là số phong phú (True)")
else:
    print(f"{num} không phải là số phong phú (False)")
    
laSoTangDan = lambda n: all(str(n)[i] <= str(n)[i+1] for i in range(len(str(n)) - 1))
num = int(input("Nhập vào số nguyên check số tăng dần: "))
if laSoTangDan(num):
    print(f"{num} là số tăng dần (True)")
else:
    print(f"{num} không phải là số tăng dần (False)")
print("-" * 30)

laSoArmstrong = lambda n: sum(int(digit) ** len(str(n)) for digit in str(n)) == n
num = int(input("Nhập vào số nguyên check số Armstrong: "))
if laSoArmstrong(num):
    print(f"{num} là số Armstrong (True)")
else:
    print(f"{num} không phải là số Armstrong (False)")