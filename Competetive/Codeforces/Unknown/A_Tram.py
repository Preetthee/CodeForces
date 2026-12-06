n = int(input())
count = 0
c = []
for i in range(n):
    a,b = map(int, input().split())
    count -= a
    count += b
    c.append(count)
print(max(c))