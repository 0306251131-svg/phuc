dem = 0
tong = 0.0

while True:
    x = float(input())
    if x == -1:
        break
    if 0 <= x <= 10:
        dem += 1
        tong += x

print(dem)
if dem == 0:
    print("Khong co")
else:
    print(f"{tong / dem:.2f}")
