

try:
    print("nhap vao so nguyen duong co 3 chu so " )
    n = int(input())
    if n >=100 and n <= 999:
        tram =  n // 100
        chuc = (n//10) % 10
        don_vi = n % 10
        daonguoc = don_vi * 100 + chuc * 10 + tram
        tong = tram + chuc + don_vi
        doi_xung = (n == daonguoc)
        armstrong = (n == tram**3 + chuc **3 + don_vi**3)

        print(daonguoc)
        print(tong)
        print(doi_xung)
        print(armstrong)
    else:
        
        print("Du lieu khong hop le") 

except ValueError:
    print("Du lieu khong hop le")
         
   
   