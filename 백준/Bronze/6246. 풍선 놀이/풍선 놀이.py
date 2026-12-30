n, m = map(int,input().split())
slot = [0] * n
for i in range(m):
    L, I = map(int,input().split())
    for j in range(L-1,len(slot),I):
        if slot[j] == 0:
            slot[j] = 1
cnt = 0
for i in range(len(slot)):
    if slot[i] == 0:
        cnt += 1
print(cnt)