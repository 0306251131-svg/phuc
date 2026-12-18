import random


def tao_phep_tinh(gioi_han=20):
    a = random.randint(1, gioi_han)
    b = random.randint(1, gioi_han)
    phep_toan = random.choice(["+", "-", "*"])
    if phep_toan == "+":
        dap_an = a + b
    elif phep_toan == "-":
        dap_an = a - b
    else:
        dap_an = a * b
    return a, phep_toan, b, dap_an


def kiem_tra_dap_an(dap_an_dung, dap_an_nguoi):
    return dap_an_dung == dap_an_nguoi, dap_an_dung


so_1, phep, so_2, dap_an_chuan = tao_phep_tinh()
tra_loi = int(input(f"Tinh nham: {so_1} {phep} {so_2} = "))
dung, dap_an_chuan = kiem_tra_dap_an(dap_an_chuan, tra_loi)

if dung:
    print("Chinh xac!")
else:
    print(f"Chua dung. Dap an la: {dap_an_chuan}")
