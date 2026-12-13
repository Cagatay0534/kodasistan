from datetime import date

ad = input("Adinizi giriniz: ")

gun = int(input("Dogum gununuzu giriniz: "))
ay = int(input("Dogum ayinizi giriniz: "))
yil = int(input("Dogum yilinizi giriniz: "))

bugun = date.today()
dogum_tarihi = date(yil, ay, gun)

if dogum_tarihi > bugun:
    print("Gecersiz dogum tarihi!")
else:
    yas = bugun.year - yil

    if (bugun.month, bugun.day) < (ay, gun):
        yas -= 1

    print("Merhaba", ad + ",", "yasiniz", yas, "dir.")