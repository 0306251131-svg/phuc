def tinh_so_hop(so_banh: int, suc_chua: int = 6) -> tuple[int, int]:
    if suc_chua <= 0 or so_banh < 0:
        raise ValueError("Du lieu khong hop le")
    so_hop = (so_banh + suc_chua - 1) // suc_chua
    con_thieu = so_hop * suc_chua - so_banh
    return so_hop, con_thieu


if __name__ == "__main__":
    banh = int(input("So luong banh: "))
    hop, thieu = tinh_so_hop(banh)
    print(f"Can {hop} hop (con trong {thieu} cho)")
