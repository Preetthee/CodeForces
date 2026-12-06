s = input()
out = ""
n = int(input())
x = list(map(int, input().split()))
for i in x:
    out+= f"{s*i}\n"
print(out.strip())