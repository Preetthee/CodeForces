n = int(input())
a = list(map(int, input().split()))
count = 0
for num in a:
    if num > 0:
        count+=num
    elif num < 0:
        count+=num
if count>0:
    print(count)
else:
    print(count*-1)