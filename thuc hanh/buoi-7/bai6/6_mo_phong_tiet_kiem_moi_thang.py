muc_tieu = int(input())
tien_moi_thang = int(input())

so_thang = 0
da_gui = 0
while da_gui < muc_tieu:
    da_gui += tien_moi_thang
    so_thang += 1

print(so_thang)
print(da_gui)
