n = int(input())
for i in range(n):
    x,y = map(int,input().split())
    if x*3 > y*2:
        print(y*2)
    else:
        print(x*3)