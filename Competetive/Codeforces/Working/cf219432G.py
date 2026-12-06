x = int(input())
out = ""
for i in range(1,x+1):
    x = int(input())
    n=1
    for i in range(1,x+1):
        n=n*i
    out+=f"{n}\n"
print(out.strip())