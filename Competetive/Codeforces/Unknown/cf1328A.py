t = int(input())
out = ""
for i in range(t):
    a,b = map(int, input().split())
    count = 0
    while a%b !=0:
        a+=1
        count+=1
    out+=f"{count}\n"
print(out.strip())