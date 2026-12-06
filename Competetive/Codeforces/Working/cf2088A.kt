x = int(input())
out = ""
for i in range(x):
    num = int(input())
    y = num - 1
    out = f"{out}" + f"{y}\n"
print(out[:-1])