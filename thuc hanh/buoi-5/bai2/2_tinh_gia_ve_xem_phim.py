def tinh_gia_ve(tuoi, gia_goc=75000, la_cuoi_tuan=False):
    if tuoi < 0:
        return None
    if tuoi < 6:
        he_so = 0.0
    elif tuoi <= 12 or tuoi >= 60:
        he_so = 0.7
    else:
        he_so = 1.0
    phu_thu = 10000 if (la_cuoi_tuan and he_so > 0) else 0
    return gia_goc * he_so + phu_thu


tuoi_khach = int(input("Nhap tuoi: "))
cuoi_tuan = input("Cuoi tuan? (y/n): ").strip().lower() == "y"
gia_ve = tinh_gia_ve(tuoi_khach, la_cuoi_tuan=cuoi_tuan)

if gia_ve is None:
    print("Tuoi khong hop le.")
else:
    print(f"Gia ve: {gia_ve:.0f} VND")
