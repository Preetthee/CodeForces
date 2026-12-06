x = input()
if ">" in x:
    x = x.replace("> ","")
    a,b = map(int, (x).split())
    if a > b:
        print(f"Right")
    else:
        print(f"Wrong")
if "<" in x:
    x = x.replace("< ","")
    a,b = map(int, (x).split())
    if a < b:
        print(f"Right")
    else:
        print(f"Wrong")
if "=" in x:
    x = x.replace("= ","")
    a,b = map(int, (x).split())
    if a == b:
        print(f"Right")
    else:
        print(f"Wrong")