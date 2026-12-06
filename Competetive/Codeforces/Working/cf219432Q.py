n = int(input())
for i in range(n):
    x = input()
    x = " ".join(x)
    x = list(map(int, x.split()))
    x = reversed(x)
    print(*x)