# in ban cuu chuong
def inBangCuuChuong():
    nhapSo = input("nhap 2 so nguyen cach nhau dau phay: ")
    #tach chuoi bang dau phay
    a, b = map(int, nhapSo.split(','))
    
    #xac dinh a>b hay b>a
    if a <= b:
        giaiPham = range(a, b + 1)
    else:
        giaiPham = range(a, b - 1, -1)
        
    for i in giaiPham:
        print(f"ban cuu chuong {i} ")
        for j in range(1, 11):
            print(f"{i} x {j} = {i * j}")
        print()
inBangCuuChuong()
# Hàm kiểm tra số nguyên tố (Hàm phụ trợ cho các yêu cầu dưới)
def laSoNt(k):
    if k < 2:
        return False
    for i in range(2, int(k**0.5) + 1):
        if k % i == 0:
            return False
    return True

def SntNhoHonN():
    n = int(input("nhap so nguyen to: "))
    print(f"cac so nguyen to nho {n} la:")
    snt_list = [str(i) for i in range(2, n) if laSoNt(i)]
    print(", ".join(snt_list))
    print()
SntNhoHonN()


def uocSoNt():
    n = int(input("nhap so nguyen duong: "))
    print(f"cac uoc so cua {n} la so nguyen to la:")
    uoc_snt = []
    for i in range(1, n + 1):
        if n % i == 0 and laSoNt(i):
            uoc_snt.append(str(i))
    print(", ".join(uoc_snt))
    print()
uocSoNt()