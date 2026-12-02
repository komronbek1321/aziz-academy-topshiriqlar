n = int(input())
sonlar = input().split()
royxat = []

for s in sonlar:
    son = int(s)
    if son > 0 and son < 100:
        royxat.append(son)
        
print(royxat)