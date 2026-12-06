t = int(input())
b = "101"
out = ""
for _ in range(t):
    n,k = map(int, input().split())
    for i in range(k):
        out += b[:k]
        if len(out) >= n:
            break
    print(out[:n])
    out = ""