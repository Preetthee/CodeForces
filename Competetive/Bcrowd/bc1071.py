x = int(input())
y = int(input())
number = [x,y]
number.sort()
x, y = number
sum = 0
for i in range(x+1,y):
    if i%2 != 0:
        sum+=i
print(sum)