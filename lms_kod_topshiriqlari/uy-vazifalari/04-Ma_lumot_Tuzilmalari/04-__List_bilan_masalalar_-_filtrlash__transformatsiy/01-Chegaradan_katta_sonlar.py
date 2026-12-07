nums = list(map(int, input().split()))
t = int(input())
greater = [str(x) for x in nums if x > t]
print(" ".join(greater))