count = 0
highest = 0
for i in range(1,101):
    num = int(input())
    if num > highest:
        count = i
        highest=num
print(f"{highest}\n{count}")