x = int(input())
sum=0
for i in range(x):
    num = int(input())
    arr = list(map(int, input().split()))
    for a in arr:
        sum+=a
    print(sum)
    sum=0