x = int(input())
if x <= 1:
    n = False
else:
    for i in range(2,x):
        if x%i==0:
            n = False
            break
        else:
            n = True
if n == True:
    print("YES")
elif n == False:
    print("NO")