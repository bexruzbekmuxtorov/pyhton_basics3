products = {}
n = int(input("Nechta mahsulot kiritasiz: "))
for i in range(n):
    name = input("Mahsulot nomi: ")
    price = int(input("Narxini kiriting: "))
    products[name] = price
total = 0
for name, price in products.items():
    if price > 100000:
        price = price * 0.9
        print(f"{name} ga chegirma qo'llandi. Yangi narx: {price}")
    total += price

print("Jami narx:", total)