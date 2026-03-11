ism = input("Ismingizni kiriting: ")
yosh = input("Yoshingizni kiriting: ")
manzil = input("Manzilingizni kiriting: ")
telefon = input("Telefon raqamingizni kiriting: ")

if ism == "" or yosh == "" or manzil == "" or telefon == "":
    print("Ma'lumot to'liq emas")
    
elif int(yosh) < 18:
    print("Kechirasiz, bu tizimdan foydalanish sizga cheklangan.")
    
else:
    profil = {
        "ism": ism,
        "yosh": int(yosh),
        "manzil": manzil,
        "telefon": telefon
    }
    
    print("Profil yaratildi!")
    print(profil)