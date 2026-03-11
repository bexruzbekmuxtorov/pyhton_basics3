even_numbers = []
odd_numbers = []

for i in range(10):
    num = int(input("Raqam kiriting: "))

    if num < 0:
        continue

    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Juft sonlar:", even_numbers)
print("Toq sonlar:", odd_numbers)