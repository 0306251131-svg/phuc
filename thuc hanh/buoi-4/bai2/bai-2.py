n = int(input("Nhập một số nguyên: "))

if n < 0:
    print("Không hợp lệ (số âm).")
elif n % 2 == 0:
    print("là số chẵn.")
else:
    print("là số lẻ.")