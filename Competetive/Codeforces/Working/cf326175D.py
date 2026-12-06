a,b,c,d = map(int, input().split())
if a + b + c == d:
    print("YES")
elif a + b + (-1*c) == d:
    print("YES")
elif a + b * c == d:
    print("YES")
elif a + (-1*b) + c == d:
    print("YES")
elif a +(-1*b) + (-1*c) == d:
    print("YES")
elif a + (-1*b) * c == d:
    print("YES")
elif a * b + c == d:
    print("YES")
elif a * b + (-1*c) == d:
    print("YES")
elif a * b * c == d:
    print("YES")
else:
    print("NO")