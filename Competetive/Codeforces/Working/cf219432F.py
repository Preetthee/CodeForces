x = int(input())
out = ""
for i in range(1,13):
    out+=f"{x} * {i} = {x*i}\n"
print(out.strip())