a = int(input())
b = list(input())
count = 0
for i in range(1, a):
    if b[i] == b[i - 1]:
        count += 1
print(count)