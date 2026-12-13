thanh_vien = input("Có phải thành viên (true/false): ")
da_tra_phi = input("Đã trả phí (true/false): ")
dieu_kien_3 = input("Có phải đã trả (true/false): ")

hop_le = ("true", "false")

if thanh_vien not in hop_le or da_tra_phi not in hop_le or dieu_kien_3 not in hop_le:
    print("Dữ liệu không hợp lệ. Chỉ nhận đúng chuỗi 'true' hoặc 'false'.")
else:
    la_thanh_vien = (thanh_vien == "true")
    la_da_tra_phi = (da_tra_phi == "true")
    la_dieu_kien_3 = (dieu_kien_3 == "true")

    if la_thanh_vien and la_da_tra_phi and la_dieu_kien_3:
        print("Được phép truy cập trang web.")
    else:
        print("Không có quyền truy cập trang web.")