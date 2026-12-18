thong_diep = "Bien o pham vi toan cuc"


def phan_tich_so(a, b):
    tong = a + b
    hieu = a - b
    tich = a * b
    return tong, hieu, tich


x = float(input("Nhap so thu nhat: "))
y = float(input("Nhap so thu hai: "))

s, d, p = phan_tich_so(x, y)
print("Tong:", s, "| Hieu:", d, "| Tich:", p)
print("Thong diep:", thong_diep)
