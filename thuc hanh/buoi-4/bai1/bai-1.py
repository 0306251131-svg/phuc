try:
    n = int(input())
except ValueError:
    print("Cần nhập số nguyên")
if n % 2 == 0:
    print("Chẵn")
else:
    print("Lẻ")