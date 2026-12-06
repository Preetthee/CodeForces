n = int(input())
out = ""
for i in range(n):
    x = int(input())
    if x < 80:
        out+="NO\n"
    elif x > 80:
        out+="YES\n"
    elif x == 80:
        out+="YES\n"
print(out.strip())