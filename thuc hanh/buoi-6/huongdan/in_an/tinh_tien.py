PHI_DONG_GAY_MAC_DINH = 10000


def tinh_tien_in(so_trang: int, don_gia: float) -> float:
    return so_trang * don_gia


def phi_dong_gay(co_dong_gay: bool = True, phi: float = PHI_DONG_GAY_MAC_DINH) -> float:
    return phi if co_dong_gay else 0.0


def tong_tien_in(so_trang: int, don_gia: float, co_dong_gay: bool = True) -> float:
    return tinh_tien_in(so_trang, don_gia) + phi_dong_gay(co_dong_gay)


if __name__ == "__main__":
    so_trang = int(input("Nhap so trang: "))
    don_gia = float(input("Nhap don gia: "))
    truc_tiep = so_trang * don_gia + PHI_DONG_GAY_MAC_DINH
    chia_ham = tong_tien_in(so_trang, don_gia, True)
    print(f"Truc tiep: {truc_tiep:.0f} | Chia ham: {chia_ham:.0f}")
