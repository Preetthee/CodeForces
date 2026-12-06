x = int(input())
inside = 0
out = 0
for i in range(x):
    num = int(input())
    if num >= 10 and num <= 20:
        inside+=1
    else:
        out+=1
print(f"{inside} in\n{out} out")