a,b,c,d = map(int, input().split())
num1 = a,b
a,b = sorted(num1)
num2 = c,d
c,d = sorted(num2)
if a<=c<=b or a<=d<=b:
    print(f"{c} {b}")
else:
    print(-1)