def tinh_diem_tb(chuyen_can: float, giua_ky: float, cuoi_ky: float) -> float:
    return chuyen_can * 0.1 + giua_ky * 0.3 + cuoi_ky * 0.6


def xep_loai(diem: float) -> str:
    if diem >= 8.5:
        return "Gioi"
    if diem >= 7.0:
        return "Kha"
    if diem >= 5.5:
        return "Trung binh"
    return "Yeu"


if __name__ == "__main__":
    cc = float(input("Diem chuyen can: "))
    gk = float(input("Diem giua ky: "))
    ck = float(input("Diem cuoi ky: "))
    tb = tinh_diem_tb(cc, gk, ck)
    print(f"DTB: {tb:.2f} - Xep loai: {xep_loai(tb)}")
