even = 0
odd = 0
positive = 0
negative = 0
for i in range(5):
    num = float(input())
    if num %2 == 0:
        even+=1
    else:
        odd+=1
    if num > 0:
        positive+=1
    elif num == 0:
        print
    else:
        negative+=1
print(f"{even} valor(es) par(es)\n{odd} valor(es) impar(es)\n{positive} valor(es) positivo(s)\n{negative} valor(es) negativo(s)")