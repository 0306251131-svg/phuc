so_gio = int(input())
if so_gio <= 0:
    print("Số giờ không hợp lệ")
elif so_gio <= 2:
    print(5000)
else:
    print(5000 + (so_gio - 2) * 2000)