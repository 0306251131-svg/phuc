from in_an.tinh_tien import tinh_tien_in


def main() -> None:
    so_trang = int(input("Nhap so trang: "))
    don_gia = float(input("Nhap don gia: "))
    print(f"Tien in: {tinh_tien_in(so_trang, don_gia):.0f}")


if __name__ == "__main__":
    main()
