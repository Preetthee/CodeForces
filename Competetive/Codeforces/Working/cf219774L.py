t = int(input())
for r in range(t):
    n = int(input())
    num = list(map(int, input().split()))
    print("\n")
    for i in range(n):
        for j in range(i+1, n+1):
            print(num[i:j])
