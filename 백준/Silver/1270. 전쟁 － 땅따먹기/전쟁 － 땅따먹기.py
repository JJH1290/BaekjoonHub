n = int(input())
for _ in range(n):
    seed = list(map(int, input().split()))
    total = seed.pop(0)
    
    chk = {}
    for i in seed:
        chk[i] = chk.get(i, 0) + 1
        
    max_val = max(chk.values())
    
    if max_val > total // 2:
        print(max(chk, key=chk.get))
    else:
        print("SYJKGW")
