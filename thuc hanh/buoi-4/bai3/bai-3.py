nam = int(input("Nhập một năm: "))

if nam <= 0:
    print("Năm không hợp lệ.")
elif (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0):
    print("là năm nhuận.")
else:
    print("không phải là năm nhuận.")