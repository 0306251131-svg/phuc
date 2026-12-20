def xet_hoc_tap(diem):
    if diem < 0 or diem > 10:
        return "Diem khong hop le", False
    if diem >= 8.0:
        xep_loai = "Gioi"
    elif diem >= 6.5:
        xep_loai = "Kha"
    elif diem >= 5.0:
        xep_loai = "Trung binh"
    else:
        xep_loai = "Yeu"
    return xep_loai, diem >= 5.0


diem_tb = float(input("Nhap diem trung binh: "))
xep_loai, dat = xet_hoc_tap(diem_tb)
print("Ket qua:", xep_loai, "| Dat mon:", "Co" if dat else "Khong")
