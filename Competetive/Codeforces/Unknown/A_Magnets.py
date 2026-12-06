n = int(input())
a = []
count = 0
y = ""
for i in range(n):
    x = input()
    if x == y:
        continue
    else:
        count+=1
    y = x
print(count)