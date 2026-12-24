import math
def la_hinh_thang_can(a,b,c):
    return (a > b > 0) and (c>(a-b)/2)

def tinh_hinh_thang_can(a,b,c):
    chu_vi = a+b+2*c
    h = math.sqrt(c**2-((a-b)/2)**2)
    dien_tich = ( a + b )* h /2
    return chu_vi, dien_tich

def tinh_chi_phi(chu_vi, dien_tich, gia_vien=40000, gia_gach=90000):
    tien_vien = chu_vi * gia_vien
    tien_gach = dien_tich * gia_gach
    tong_chi_phi = tien_vien + tien_gach
    return tien_vien,tien_gach,tong_chi_phi

giam_gia = lambda tong_chi_phi: tong_chi_phi * 0,9