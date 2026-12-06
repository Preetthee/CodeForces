n = int(input())
x = list(map(int, input().split()))
y = list(reversed(x))
if x == y:
    print("YES")
else:
    print("NO")