n = int(input())
sonlar = input().split()
royxat = []

for s in sonlar:
    son = int(s)
    if son > 10:
        royxat.append(son)
        
print(royxat)