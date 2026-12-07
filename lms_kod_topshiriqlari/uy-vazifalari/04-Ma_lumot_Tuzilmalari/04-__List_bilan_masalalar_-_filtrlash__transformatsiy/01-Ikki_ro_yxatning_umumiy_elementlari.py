a = input().split()
b = set(input().split())

common = []
for x in a:
    if x in b and x not in common:
        common.append(x)
        
print(" ".join(common))