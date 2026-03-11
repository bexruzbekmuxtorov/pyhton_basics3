products = {}
n = int(input("Nechta mahsulot: "))
for i in range(n):
    name = input("Mahsulot nomi: ")
    price = int(input("Narxi: "))
    products[name] = price
total = sum(products.values())
if total > 1000000:
    total *= 0.9
elif total > 500000:
    total *= 0.95

print("Chegirmadan keyingi jami narx:", total)