from in_an.tinh_tien import PHI_DONG_GAY_MAC_DINH, tong_tien_in


def main() -> None:
    so_trang = int(input("Nhap so trang: "))
    don_gia = float(input("Nhap don gia: "))
    truc_tiep = so_trang * don_gia + PHI_DONG_GAY_MAC_DINH
    chia_ham = tong_tien_in(so_trang, don_gia, True)
    print(f"Truc tiep: {truc_tiep:.0f} | Chia ham: {chia_ham:.0f} | Khop: {truc_tiep == chia_ham}")


if __name__ == "__main__":
    main()
