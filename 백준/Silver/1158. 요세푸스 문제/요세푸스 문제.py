N, K = map(int, input().split())
s = []
answer = []
num = 0

for i in range(N):
    s.append(i + 1)

for i in range(1, N + 1):
    num = (num + K - 1) % len(s)
    answer.append(s[num])
    s.remove(s[num])

print("<", end="")
print(*answer, sep=", ", end="")
print(">")