n = int(input())
sonlar = input().split()
royxat = []

for s in sonlar:
    son = int(s)
    royxat.append(son * son)
    
print(royxat)