a = int(input())
b = int(input())
c = int(input())
num = a*b*c
num = str(num)
lit = [0] * 10
for i in range(len(num)):
    lit[int(num[i])] += 1
for i in range(len(lit)):
    print(lit[i])