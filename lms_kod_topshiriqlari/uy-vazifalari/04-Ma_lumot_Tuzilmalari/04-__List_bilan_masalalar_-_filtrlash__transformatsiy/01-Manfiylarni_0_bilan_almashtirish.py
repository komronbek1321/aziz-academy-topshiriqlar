
nums = list(map(int, input().split()))
result = [str(0 if x < 0 else x) for x in nums]
print(" ".join(result))