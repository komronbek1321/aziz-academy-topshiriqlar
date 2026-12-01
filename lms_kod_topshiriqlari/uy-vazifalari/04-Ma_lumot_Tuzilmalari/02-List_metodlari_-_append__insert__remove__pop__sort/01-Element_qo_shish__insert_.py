items = input().split()
p = int(input())
x = input().strip()

items.insert(p, x)
print(" ".join(items))