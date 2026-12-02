n = int(input())
sonlar = input().split()
royxat = []

for s in sonlar:
    son = int(s)
    if son % 2 == 0:
        royxat.append(son * 10)
        
print(royxat)