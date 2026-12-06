x,y = input().split()
out = ""
for i in range(int(x),(int(y)+1)):
    if any(digits in f"{i}" for digits in "12356890"):
        continue
    else:
        out+= f"{i} "
if out == "":
    print(-1)
else:
    print(out.strip())