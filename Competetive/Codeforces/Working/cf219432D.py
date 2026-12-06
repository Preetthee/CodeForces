out = ""
while True:
    x = int(input())
    if x == 1999:
        out+="Correct\n"
        break
    else:
        out+="Wrong\n"
print(out.strip())