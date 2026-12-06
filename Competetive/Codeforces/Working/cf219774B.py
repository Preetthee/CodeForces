n = int(input())
a = list(map(int,input().split()))
x = int(input())
count = 0
if x not in a:
    print("-1")
else:
    for i in a:
        if i == x:
            break
        elif i != x:
            count+=1
    print(count)