n = int(input())
nums = list(map(int, input().split()))
even, odd, pos, neg = 0,0,0,0
for i in nums:
    if i%2 == 0:
        even+=1
    if i%2 != 0:
        odd+=1
    if i > 0:
        pos+=1
    if i < 0:
        neg+=1
print(f"Even: {even}\nOdd: {odd}\nPositive: {pos}\nNegative: {neg}")