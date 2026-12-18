n = int(input())
M = map(int,input().split())
M = sorted(M)
S = []
if len(M) % 2 != 0:
    S.append(M.pop(len(M)-1))
for i in range(len(M)//2):
    S.append(M[i]+M[len(M)-1-i])
S = sorted(S)
print(S[len(S)-1])

    