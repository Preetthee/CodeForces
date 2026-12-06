x = input()
nums = list(map(int, input().split()))
nums = sorted(nums,reverse=True)
print(nums[0])