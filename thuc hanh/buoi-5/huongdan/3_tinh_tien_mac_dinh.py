def tinh_tien(don_gia, so_luong=1, giam_gia=0.0):
    tam_tinh = don_gia * so_luong
    return tam_tinh * (1 - giam_gia)


print("1 san pham mac dinh:", tinh_tien(50000))
print("3 san pham, giam 10%:", tinh_tien(50000, 3, 0.1))
