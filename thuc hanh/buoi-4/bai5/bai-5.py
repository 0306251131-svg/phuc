a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Độ dài các cạnh phải lớn hơn 0.")
elif (a + b > c) and (a + c > b) and (b + c > a):
    print("Ba cạnh này tạo thành một tam giác.")
else:
    print("Ba cạnh này không tạo thành tam giác.")