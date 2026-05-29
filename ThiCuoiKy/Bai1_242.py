#nhap chu lieu tu ban phim
dai = float(input("nhap chieu dai day hinh khoi chu nhat: "))
rong = float(input("nhap chieu rong day hinh khoi chu nhat: "))
cao = float(input("nhap chieu cao hinh  khoi chu nhat: "))
soLe = int(input("nhap so le an hien thi: "))
#tinh dien tich va the tich
dienTichDay = dai * rong
theTich = dienTichDay * cao
#in ra man hinh ma unicode u00b2 va u00b3
print(f"Dien tich day hinh chu nhat = {dienTichDay:.{soLe}f} cm\u00b2")
print(f"the tich hinh khoi chu nhat = {theTich:.{soLe}f} cm\u00b3")

