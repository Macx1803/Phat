soDongNhatAll = lambda x: all(s == str(x)[0] for s in str(x))
soDongNhatAny = lambda x: not any(s != str(x)[0] for s in str(x))

print("cac so dong nhat")

print("cach all:")
for num in range(1, 10001):
    if soDongNhatAll(num):
        print(num, end=" ")
print("\n")

print("cach any:")
for num in range(1, 10001):
    if soDongNhatAny(num):
        print(num, end=" ")
print("\n" + "-"*50)

soHoanThien = lambda x: x == sum(i for i in range(1, x) if x % i == 0) and x > 0

print("cac so hoan thien")
for num in range(1, 10001):
    if soHoanThien(num):
        print(f"so hoan thien: {num}")