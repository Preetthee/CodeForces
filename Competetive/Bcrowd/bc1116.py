n = int(input())
out = ""
for i in range(n):
    x,y = map(int, input().split())
    if y == 0:
        out += "divisao impossivel\n"
    else:
        out += f"{x/y:.1f}\n"
print(out.strip())