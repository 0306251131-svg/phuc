import math

a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))

if a <= 0 or b <= 0 or c <= 0 or not (a + b > c and a + c > b and b + c > a):
    print("Ba cạnh này không tạo thành tam giác.")
else:
    vuong = (
        math.isclose(a**2 + b**2, c**2)
        or math.isclose(a**2 + c**2, b**2)
        or math.isclose(b**2 + c**2, a**2)
    )
    can = (a == b) or (a == c) or (b == c)

    if a == b == c:
        print("Tam giác đều.")
    elif vuong and can:
        print("Tam giác vuông cân.")
    elif vuong:
        print("Tam giác vuông.")
    elif can:
        print("Tam giác cân.")
    else:
        print("Tam giác thường.")