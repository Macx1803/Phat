
kiemTraBoi= lambda n: n % 13 == 0 or n % 19 == 0

n = int(input("nhap so nguyen n co la boi so cua 13 va 19 khong: "))
ketQuaBoi = kiemTraBoi(n) 

if ketQuaBoi:
    print(f"{n}la boi cu 13 va 19.")
else:
    print(f"{n} khong phai boi cua 13 va 19.")

print("-" * 30)

phanLoaiTG = lambda a, b, c: (
    "khong phai tam giac" if not (a + b > c and a + c > b and b + c > a) else
    "tam giac deu" if a == b == c else
    "tam giac vuong can" if (a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2) and (a==b or b==c or a==c) else
    "tam giac vuong" if (a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2) else
    "tam giac can" if (a == b or b == c or a == c) else
    "tam giac thuong"
)
print("nhap 3 canh tam giac:")
a = float(input("Nhap canh a: "))
b = float(input("Nhap canh b: "))
c = float(input("Nhap canh c: "))

loaiTG = phanLoaiTG(a, b, c)
print(f"ket qua TG {loaiTG}")


