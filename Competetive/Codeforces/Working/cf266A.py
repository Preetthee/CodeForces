n = int(input())
m = input()
count = 0
for i in range(n-1):
    if m[i] == m[i+1]:
        m.replace(f"{m[i+1]}","")
        count+=1
print(count)