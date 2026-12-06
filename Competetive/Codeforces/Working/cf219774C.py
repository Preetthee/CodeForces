n = int(input())
x = list(map(int, input().split()))
out = ""
for i in range(0,n):
    if x[i] > 0:
        x[i] = 1
    elif x[i] < 0:
        x[i] = 2
    elif x[i] == 0:
        x[i] = 0
    out = out + f"{x[i]} "
print(out)