out = ""
while True:
    x,y = map(int, input().split())
    num = [x,y]
    num.sort()
    x,y = num
    if x <= 0 or y <=0:
        break
    else:
        nums = ""
        sum = 0
        for i in range(x,y+1):
            nums+=f"{i} "
            sum+=i
        out+= nums + "sum =" + f"{sum}\n" 
print(out.strip())