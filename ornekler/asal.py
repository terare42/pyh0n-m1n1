# py2pm1 örneği: 1 ile sınır arasındaki asal sayılar
def asal_mi(n):
    if n < 2:
        return False
    bolen = 2
    while bolen * bolen <= n:
        if n % bolen == 0:
            return False
        bolen += 1
    return True

sinir = int(input("Sınır? "))
adet = 0
for sayi in range(sinir + 1):
    if asal_mi(sayi):
        adet += 1
        print(sayi, end=" ")
print()
print(f"{adet} asal bulundu, ortalama aralık {sinir / adet}")
