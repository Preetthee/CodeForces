k,n,w = map(int, input().split())
t = 0
for i in range(1, w + 1):
    t += k * i
if t > n:
    print(t - n)
else:
    print(0)