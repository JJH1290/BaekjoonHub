n = int(input())
cards = []
top = 0

for i in range(n):
    cards.append(i+1)
while len(cards) != top+1:
    top+=1
    cards.append(cards[top])
    top+=1
print(cards[top])
    