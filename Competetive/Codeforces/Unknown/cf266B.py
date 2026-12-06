a,b = map(int, input().split())
x = input()
x = list(x)
for i in range(b):
    j=0
    while j < a-1:
        if x[j] == "B" and x[j+1] == "G":
            x[j],x[j+1] = "G","B"
            j+=1
        j+=1
print("".join(x))