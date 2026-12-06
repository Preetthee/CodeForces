n,t = map(int, input().split())
a = input()
for i in range(t):
    j = 0
    while j < n - 1:
        if a[j] == 'B' and a[j+1] == 'G':
            a = a[:j] + 'GB' + a[j+2:]
            j += 1
        j += 1
print(a)