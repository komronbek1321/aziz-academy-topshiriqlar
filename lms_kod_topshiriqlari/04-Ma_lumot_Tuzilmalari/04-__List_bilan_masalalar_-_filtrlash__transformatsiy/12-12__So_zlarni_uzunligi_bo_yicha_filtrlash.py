n = int(input())
sozlar = input().split()
royxat = []

for soz in sozlar:
    if len(soz) >= n:
        royxat.append(soz)
        
print(royxat)