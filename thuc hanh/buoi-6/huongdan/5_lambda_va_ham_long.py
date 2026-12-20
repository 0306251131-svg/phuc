def tao_bo_tinh_thue(thue_suat: float):
    def tinh_thue(tien: float) -> float:
        return tien * thue_suat

    return tinh_thue


tinh_vat_8 = tao_bo_tinh_thue(0.08)
giam_gia_theo_moc = lambda tien, moc=100000: tien * 0.9 if tien >= moc else tien


def main() -> None:
    gia = float(input("Nhap so tien: "))
    sau_giam = giam_gia_theo_moc(gia)
    print(f"Sau giam: {sau_giam:.0f} | VAT 8%: {tinh_vat_8(sau_giam):.0f}")


if __name__ == "__main__":
    main()
