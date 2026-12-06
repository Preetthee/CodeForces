a = input()
b = ""
for i in a:
    if i == "\\":
        break
    else:
        b+=f"{i}"
print(b)