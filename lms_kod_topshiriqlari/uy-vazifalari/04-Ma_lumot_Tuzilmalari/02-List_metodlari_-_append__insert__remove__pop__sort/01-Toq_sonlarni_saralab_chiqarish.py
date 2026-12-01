n = int(input())

odds = []
for _ in range(n):
    x = int(input())
    if x % 2 != 0:
        odds.append(x)
        
odds.sort()
print(" ".join(str(x) for x in odds))
