n = int(input())
for i in range(n):
    x,y = map(int, input().split())
    a = input()
    b = a[::-1]
    for i in range(x):
        count = 0
        if a[i] == b[i]:
            count+=1
    if count == y:
        print("YES")
    else:
        print("NO")