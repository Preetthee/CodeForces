out = ""
while True:
    x,y = map(int,input().split())
    if x == 0 or y == 0:
        break
    elif x >= 0 and y >=0:
        out += "primeiro\n"
    elif x >= 0 and y <=0:
        out += "quarto\n"
    elif x <= 0 and y <=0:
        out += "terceiro\n"
    elif x <= 0 and y >=0:
        out += "segundo\n"
print(out.strip())