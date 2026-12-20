def doi_phut(tong_phut: int) -> tuple[int, int]:
    if tong_phut < 0:
        raise ValueError("So phut khong duoc am")
    return tong_phut // 60, tong_phut % 60


if __name__ == "__main__":
    phut = int(input("Nhap tong so phut: "))
    gio, du = doi_phut(phut)
    print(f"{gio} gio {du} phut")
