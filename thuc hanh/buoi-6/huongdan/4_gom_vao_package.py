from in_an import phi_dong_gay, tinh_tien_in, tong_tien_in


def main() -> None:
    so_trang = int(input("Nhap so trang: "))
    don_gia = float(input("Nhap don gia: "))
    print("Tien in:", tinh_tien_in(so_trang, don_gia))
    print("Phi dong gay:", phi_dong_gay(True))
    print("Tong:", tong_tien_in(so_trang, don_gia, True))


if __name__ == "__main__":
    main()
