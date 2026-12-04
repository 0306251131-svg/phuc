dai = float(input("Chiều dài (cm): "))
rong = float(input("Chiều rộng (cm): "))

dien_tich = dai * rong
chu_vi = 2 * (dai + rong)

print("Diện tích:", dien_tich, "cm²")
print("Chu vi:", chu_vi, "cm")

pi = 3.14159
ban_kinh = float(input("Bán kính (cm): "))

dien_tich_tron = pi * ban_kinh ** 2

print(f"Diện tích hình tròn: {dien_tich_tron:.2f} cm²")