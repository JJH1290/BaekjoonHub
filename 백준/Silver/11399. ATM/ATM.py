import sys
input = sys.stdin.readline

n = int(input())
p = list(map(int,input().split()))
p.sort()
np = [0] * n
np[0] = p[0]
for i in range(1,n):
    np[i] = np[i-1] +p[i]
num = 0
for i in range(n):
    num += np[i]
print(num)