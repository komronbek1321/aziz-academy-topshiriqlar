n = int(input())
sonlar = input().split()
royxat = []

for s in sonlar:
    son = int(s)
    royxat.append(abs(son))
    
print(royxat)