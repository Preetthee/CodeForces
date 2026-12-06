out = ""
while True:
    num = list(map(int, input().split()))
    num.sort()
    x,y = num
    if y == 0 or x == 0 or sum == 0:
        break
    elif y != 0:
        sum = 0
        output2 = ""
        for i in range(x,y+1):
            sum+=i
            output2 = f"{output2}" + f"{i} "
        out +=f"{output2}Sum={sum}\n"
print(f"{out[:-1]}")