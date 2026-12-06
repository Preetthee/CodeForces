a = []
count = 0
count2 = ""
while True:
    x = float(input())
    if x <= 10 and x >= 0:
        a.append(x)
        count+=1
    else:
        count2+= "nota invalida\n"
    if count == 2:
        break
i,j = a
b = (i+j)/2
print(f"{count2}media = {b}")