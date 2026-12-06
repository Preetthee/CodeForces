n,t = map(int, input().split())
s = list(input().strip())

for j in range(t):
    for i in range(0,n-1):
        if s[i] == "B" and s[i+1] == "G":
            s[i],s[i+1] = "G","B"
        i+=2
        

print(*s,n,t)