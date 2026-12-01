n = int(input())

nums = []
for _ in range(n):
    nums.append(int(input()))
    
nums.sort()
print(" ".join(str(x) for x in nums))