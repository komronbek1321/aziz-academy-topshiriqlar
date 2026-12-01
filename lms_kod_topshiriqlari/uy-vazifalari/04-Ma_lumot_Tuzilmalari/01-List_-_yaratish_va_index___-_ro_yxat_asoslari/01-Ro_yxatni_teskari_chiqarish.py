nums = input().split()

reversed_items = []
for i in range(len(nums) - 1, -1, -1):
    reversed_items.append(nums[i])
    
print(" ".join(reversed_items))