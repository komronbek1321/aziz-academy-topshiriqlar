n = int(input())
sonlar = input().split()
royxat = []

for s in sonlar:
    son = int(s)
    if son % 2 == 1:
        royxat.append(son * son)
        
print(royxat)