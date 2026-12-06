n = int(input())
x = list(map(int, input().split()))
out = ""
for i in range(0,n):
    if x[i] <= 10:
        out = out + f"A[{i}] = {x[i]}\n"
print(out.strip())