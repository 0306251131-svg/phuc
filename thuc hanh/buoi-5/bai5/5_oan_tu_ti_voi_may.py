import random

LUA_CHON = ("bua", "keo", "bao")


def xac_dinh_ket_qua(nguoi, may):
    if nguoi not in LUA_CHON:
        return "Lua chon khong hop le", 0
    if nguoi == may:
        return "Hoa", 0
    if (
        (nguoi == "bua" and may == "keo")
        or (nguoi == "keo" and may == "bao")
        or (nguoi == "bao" and may == "bua")
    ):
        return "Ban thang", 1
    return "May thang", -1


chon_nguoi = input("Chon (bua / keo / bao): ").strip().lower()
chon_may = random.choice(LUA_CHON)
ket_qua, diem = xac_dinh_ket_qua(chon_nguoi, chon_may)
print(f"May chon: {chon_may} -> {ket_qua} (Diem van: {diem})")
