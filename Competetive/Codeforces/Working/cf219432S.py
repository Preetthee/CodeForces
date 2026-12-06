t = int(input())
for i in range(t):
    x,y = map(int, input().split())
    num = [x,y]
    num.sort()
    x,y = num
    sum = 0
    for j in range(x+1,y):
        if j%2 != 0:
            sum+=j
    print(sum)