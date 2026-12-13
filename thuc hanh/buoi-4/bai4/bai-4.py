diem = float(input("Nhập điểm (0 - 100): "))

if diem < 0 or diem > 100:
    print("Điểm không hợp lệ.")
elif diem >= 90:
    print("Xếp loại: Xuất sắc")
elif diem >= 80:
    print("Xếp loại: Giỏi")
elif diem >= 70:
    print("Xếp loại: Khá")
elif diem >= 50:
    print("Xếp loại: Trung bình")
else:
    print("Xếp loại: Yếu")