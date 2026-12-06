x = int(input())
y = int(input())
if y%x == 0 or x%y > 0:
    sum = int(((y/x)/5)+1)
else:
    sum = int((y/x)/5)
print(sum)