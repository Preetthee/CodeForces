count = 0
average = 0
for i in range(6):
    num = float(input())
    if num > 0:
        count+=1
        average+=num
average = average/count
print(f"{count} valores positivos\n{average:.1f}")