from hinh_hoc import la_hinh_thang_can,tinh_hinh_thang_can,tinh_chi_phi,giam_gia

a = float(input())
b = float(input())
c = float(input())

if not la_hinh_thang_can(a,b,c):
    print("khong hop le")
else:
    chu_vi,dien_tich = tinh_hinh_thang_can(a,b,c) 
    tong_chi_phi = tinh_chi_phi(chu_vi, dien_tich)
    tien_sau_giam = giam_gia(tong_chi_phi)

    print(f"{chu_vi}")
print(f{dien_tich})
print(f"{tong_chi_phi}")
print(f"{tien_sau_giam}")