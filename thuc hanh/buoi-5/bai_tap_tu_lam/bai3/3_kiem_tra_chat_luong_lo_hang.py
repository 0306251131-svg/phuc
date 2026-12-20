def kiem_tra_lo_hang(tong_sp, so_loi, nguong_loi_toi_da=5.0):
    if tong_sp <= 0 or so_loi < 0 or so_loi > tong_sp:
        return None, 0.0, "Du lieu khong hop le"
    ty_le_loi = (so_loi / tong_sp) * 100
    dat_chuan = ty_le_loi <= nguong_loi_toi_da
    return dat_chuan, ty_le_loi, ("Dat" if dat_chuan else "Khong dat")


tong = int(input("Nhap tong so san pham: "))
loi = int(input("Nhap so san pham loi: "))
dat_chuan, ty_le, trang_thai = kiem_tra_lo_hang(tong, loi)

if dat_chuan is None:
    print(trang_thai)
else:
    print(f"Ty le loi: {ty_le:.2f}% | Danh gia: {trang_thai}")
