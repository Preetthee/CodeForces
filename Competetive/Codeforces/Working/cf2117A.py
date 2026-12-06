t = int(input())
out = ""
for i in range(t):
    n,x = map(int, input().split())
    a = list(input().split())
    y = 0
    z = ""
    for j in range(n):
        if j < len(a) and j + x < len(a):
            if a[j] == "1" and a[j+x] == "1":
                y = 1
            else:
                y = 0
    if y == 1:
        out+="NO\n"
    elif y == 0:
        out+="YES\n"
print(out)