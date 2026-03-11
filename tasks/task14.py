even = []
odd = []
for i in range(10):
    num = int(input("Son kiriting: "))
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
print("Juft sonlar:", even)
print("Toq sonlar:", odd)