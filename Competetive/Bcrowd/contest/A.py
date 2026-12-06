x,y = map(int, input().split())
num = y
while y%x != 0:
    y+=1
output = y-num
print(output)