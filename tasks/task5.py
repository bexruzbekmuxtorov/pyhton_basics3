numbers = []
for i in range(10):
    num = int(input("Raqam kiriting: "))
    numbers.append(num)
unique_numbers = list(set(numbers))

print("Takrorlanmas raqamlar:", unique_numbers)