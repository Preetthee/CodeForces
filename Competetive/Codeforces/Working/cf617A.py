x = int(input())
y = 5,4,3,2,1
count = 0
for i in y:
    while (x-i)>=0:
        x = x-i
        count+=1
    if x <= 0:
        break
print(count)