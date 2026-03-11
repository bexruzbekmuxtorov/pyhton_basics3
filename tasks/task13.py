n = int(input("Nechta Fibonacci soni kerak"))
fib = [0, 1]
i = 2
while i < n:
    next_num = fib[i-1] + fib[i-2]
    fib.append(next_num)
    i += 1
print("Fibonacci", fib[:n])