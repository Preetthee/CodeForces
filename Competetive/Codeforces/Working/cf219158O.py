x = input()
if "+" in x:
    x = x.replace("+"," ")
    a,b = map(int, (x).split())
    print(f"{a+b:.0f}")
elif "-" in x:
    x = x.replace("-"," ")
    a,b = map(int, (x).split())
    print(f"{a-b:.0f}")
elif "*" in x:
    x = x.replace("*"," ")
    a,b = map(int, (x).split())
    print(f"{a*b:.0f}")
elif "/" in x:
    x = x.replace("/"," ")
    a,b = map(int, (x).split())
    print(f"{a/b:.0f}")