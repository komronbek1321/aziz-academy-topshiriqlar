elements = input().split()
v = input().strip()

count = 0
for item in elements:
    if item == v:
        count += 1
        
print(count)