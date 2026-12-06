n = int(input())
x = [n]
for i in range(1, 10):
    n *= 2
    x.append(n)

for index, value in enumerate(x):
    print(f"N[{index}] = {value}")
    