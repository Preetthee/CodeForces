out = ""
while True:
    x,y = list(map(int, input().split()))
    if y == x or x == y:
        break
    elif y < x:
        out += "Decrescente\n"
    elif y > x:
        out += "Crescente\n"
print(out.strip())