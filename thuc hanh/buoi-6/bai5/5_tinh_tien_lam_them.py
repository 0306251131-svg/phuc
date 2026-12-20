def tinh_tien_lam_them(so_gio: float, luong_gio: float, he_so: float = 1.5) -> float:
    if so_gio <= 0 or luong_gio <= 0:
        return 0.0
    return so_gio * luong_gio * he_so


if __name__ == "__main__":
    gio = float(input("So gio lam them: "))
    luong = float(input("Luong theo gio: "))
    print(f"Tien lam them: {tinh_tien_lam_them(gio, luong):.0f}")
