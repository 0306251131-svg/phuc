diem = float(input())
vang = int(input())
if not (0 <= diem <= 10) or vang < 0:
    print("Dữ liệu không hợp lệ")
elif diem >= 9 and vang == 0:
    print("Học bổng A")
elif diem >= 8 and vang <= 1:
    print("Học bổng B")
else:
    print("Chưa đạt")