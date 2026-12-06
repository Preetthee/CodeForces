n = int(input())
for i in range(n):
    x = int(input())
    a = list(map(int,input().split()))
    b = list(reversed(a))
    if a == b:
        print(0)