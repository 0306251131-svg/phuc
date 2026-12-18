def c_sang_f(do_c):
    return do_c * 1.8 + 32


def f_sang_c(do_f):
    return (do_f - 32) / 1.8


c = float(input("Nhap nhiet do (C): "))
print(f"{c} C = {c_sang_f(c):.2f} F")
