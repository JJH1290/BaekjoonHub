n = int(input())
fib = [0,1]

for i in range(n-1):
    fib.append(fib[(len(fib)-1)]+fib[(len(fib)-2)])
print(fib[len(fib)-1])