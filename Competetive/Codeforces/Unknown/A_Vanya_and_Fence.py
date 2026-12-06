n,h = map(int, input().split())
hs = list(map(int, input().split()))
w = 0
for i in hs:
    if i > h:
        w += 2
    else:
        w += 1
print(w)