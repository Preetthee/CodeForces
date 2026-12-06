n = int(input())
out = ""
for i in range(2,n+1,2):
    out+= f"{i}\n"
if len(out) == 0:
    print(-1)
else:
    print(out.strip())