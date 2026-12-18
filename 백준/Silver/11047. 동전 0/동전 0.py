n, sum = map(int, input().split())
coins = []
cnt = 0
for i in range(n):
    new = int(input())
    coins.append(new)
coins = sorted(coins,reverse = True)
for i in range(len(coins)):
    if sum >= coins[i]:
        cnt += sum // coins[i]
        sum %= coins[i]

print(cnt)
