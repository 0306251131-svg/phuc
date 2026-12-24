n = int(input())
ket_qua = []
for i in range(1, n + 1):
    if i % 3 == 0:
        ket_qua.append(str(i))

if ket_qua:
    print(" ".join(ket_qua))
else:
    print("Khong co")
