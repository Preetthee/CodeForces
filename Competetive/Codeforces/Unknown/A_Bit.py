t = int(input())
count = 0
for _ in range(t):
    a = input()
    if "++" in a:
        count += 1
    elif "--" in a:
        count -= 1
print(count)