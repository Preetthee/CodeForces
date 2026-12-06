x = int(input())
output = ""
for y in range(x):
    i = int(input())
    if i%2 == 0 and i > 0:
        output = output + ("EVEN POSITIVE\n")
    elif i%2 == 0 and i < 0:
        output = output + ("EVEN NEGATIVE\n")
    elif i%2 != 0 and i > 0:
        output = output + ("ODD POSITIVE\n")
    elif i%2 != 0 and i < 0:
        output = output + ("ODD NEGATIVE\n")
    elif i == 0:
        output = output + ("NULL\n")
print(output[:-1])