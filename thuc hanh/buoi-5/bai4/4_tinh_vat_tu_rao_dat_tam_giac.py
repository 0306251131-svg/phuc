import math


def tinh_thong_so_tam_giac(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return None
    if a + b <= c or a + c <= b or b + c <= a:
        return None
    chu_vi = a + b + c
    nua_chu_vi = chu_vi / 2
    dien_tich = math.sqrt(nua_chu_vi * (nua_chu_vi - a) * (nua_chu_vi - b) * (nua_chu_vi - c))
    return chu_vi, dien_tich


def tinh_vat_tu_rao(chu_vi, chieu_dai_thanh=3.0, so_coc_moi_thanh=2):
    so_thanh = math.ceil(chu_vi / chieu_dai_thanh)
    so_coc = so_thanh * so_coc_moi_thanh + 1
    return so_thanh, so_coc


canh_a = float(input("Nhap canh a (m): "))
canh_b = float(input("Nhap canh b (m): "))
canh_c = float(input("Nhap canh c (m): "))

thong_so = tinh_thong_so_tam_giac(canh_a, canh_b, canh_c)
if thong_so is None:
    print("Ba canh khong tao thanh tam giac hop le.")
else:
    chu_vi, dien_tich = thong_so
    so_thanh, so_coc = tinh_vat_tu_rao(chu_vi)
    print(f"Chu vi: {chu_vi:.2f} m | Dien tich: {dien_tich:.2f} m2")
    print(f"So thanh rao can mua: {so_thanh} | So coc du kien: {so_coc}")
