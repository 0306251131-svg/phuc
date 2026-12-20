def tinh_tien_gui_xe(so_gio: float, don_gia_gio: float = 5000.0, phu_thu: float = 0.0) -> float:
    if so_gio <= 0:
        return 0.0
    gio_tinh = int(so_gio) if so_gio.is_integer() else int(so_gio) + 1
    return gio_tinh * don_gia_gio + phu_thu


if __name__ == "__main__":
    gio = float(input("So gio gui: "))
    print(f"Tien gui xe: {tinh_tien_gui_xe(gio):.0f} VND")
