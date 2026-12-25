n = int(input())
jami = 0
for _ in range(n):
    nom, narx, soni = input().split()
    narx = int(narx)
    soni = int(soni)
    summa = narx * soni
    print(f"{nom}: {summa}")
    jami += summa
print(f"Jami: {jami}")
