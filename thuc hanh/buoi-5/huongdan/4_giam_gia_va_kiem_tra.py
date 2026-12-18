def tinh_gia_sau_giam(gia, phan_tram_giam):
    if gia < 0 or phan_tram_giam < 0 or phan_tram_giam > 100:
        return None
    return gia * (1 - phan_tram_giam / 100)


gia_goc = float(input("Nhap gia goc: "))
giam = float(input("Nhap phan tram giam (0-100): "))

ket_qua = tinh_gia_sau_giam(gia_goc, giam)
if ket_qua is None:
    print("Du lieu khong hop le.")
else:
    print(f"Gia sau giam: {ket_qua:.0f}")
