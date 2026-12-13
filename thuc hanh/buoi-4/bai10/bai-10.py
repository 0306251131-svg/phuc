tuoi = int(input("Nhập tuổi của bạn: "))

if tuoi < 0:
    print("Tuổi không hợp lệ.")
elif tuoi < 18:
    print(f"Bạn {tuoi} tuổi - Chào bạn trẻ!")
else:
    print(f"Bạn {tuoi} tuổi - Chào mừng bạn!")