count = 0
for i in range(5):
    num = float(input())
    if num %2 == 0:
        count+=1
print(f"{count} valores positivos")