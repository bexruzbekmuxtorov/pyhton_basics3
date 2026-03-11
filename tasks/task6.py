xarajatlar = {}
n = int(input("Nechta mahsulot kiritasiz: "))
for i in range(n):
    name = input("Mahsulot nomi: ")
    price = int(input("Narxini kiriting: "))
    xarajatlar[name] = price
total = 0
for name, price in xarajatlar.items():
    if price > 1000000:
        print(f"{name}{price}")
    total += price

print("Jami narx:", total , "jami harajatlar 1miliondan oshipti iltimos bujetni qayta korip chiqing")
