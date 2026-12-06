x = int(input())
a = list(map(int, input().split()))
min = sorted(a)[0]
max = sorted(a,reverse=True)[0]
for i in range(x):
    if a[i] == min:
        a[i] = max
    elif a[i] == max:
        a[i] = min
print(*a)