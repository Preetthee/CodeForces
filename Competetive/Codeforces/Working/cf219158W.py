x = input()
if "+" in x:
    x = x.replace("+ ","")
    x = x.replace("= ","")
    a,b,c = map(int, (x).split())
    if a + b == c:
        print(f"Yes")
    else:
        print(f"{a + b}")
if "- " in x:
    x = x.replace("- ","")
    x = x.replace("= ","")
    a,b,c = map(int, (x).split())
    if a - b == c:
        print(f"Yes")
    else:
        print(f"{a - b}")
if "*" in x:
    x = x.replace("* ","")
    x = x.replace("= ","")
    a,b,c = map(int, (x).split())
    if a * b == c:
        print(f"Yes")
    else:
        print(f"{a * b}")