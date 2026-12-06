n = int(input())
x = list(map(int, input().split()))
y = sorted(x)
for i in range(0,n):
    if x[i] == y[0]:
        out = f"{x[i]} {i+1}"
        break
print(out)