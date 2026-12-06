n = int(input())+1
while True:
    if len(set(str(n))) < 4:
        n+=1
    else:
        break
print(n)