so_vo = int(input("Số quyển vở: "))
suc_chua = int(input("Sức chứa mỗi thùng: "))

thung_day = so_vo // suc_chua
vo_le = so_vo % suc_chua

print("Số thùng đầy:", thung_day)
print("Số vở lẻ:", vo_le)
print("Cần thêm thùng:", vo_le > 0)