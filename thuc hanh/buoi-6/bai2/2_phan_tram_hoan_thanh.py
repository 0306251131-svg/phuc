def tinh_phan_tram(da_lam: float, muc_tieu: float) -> float:
    if muc_tieu <= 0:
        return 0.0
    return (da_lam / muc_tieu) * 100


if __name__ == "__main__":
    da_lam = float(input("So buoi/bai da lam: "))
    muc_tieu = float(input("Muc tieu: "))
    print(f"Hoan thanh: {tinh_phan_tram(da_lam, muc_tieu):.1f}%")
