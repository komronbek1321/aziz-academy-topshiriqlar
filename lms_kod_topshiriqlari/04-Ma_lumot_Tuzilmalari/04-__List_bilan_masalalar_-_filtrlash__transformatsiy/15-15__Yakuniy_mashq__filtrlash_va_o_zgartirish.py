n = int(input())
sonlar = input().split()
royxat = []

for s in sonlar:
    son = int(s)
    if son > 0:
        royxat.append(son * 2)
        
print(royxat)