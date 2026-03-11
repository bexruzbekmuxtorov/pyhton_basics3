numbers = []
for i in range(10):
    num = int(input("Raqam kiriting: "))
    numbers.append(num)
duplicates = []
unique = []
for num in numbers:
    if numbers.count(num) > 1:
        if num not in duplicates:
            duplicates.append(num)
    else:
        unique.append(num)
print("Takrorlangan raqamlar:", duplicates)
print("Takrorlanmagan raqamlar:", unique)