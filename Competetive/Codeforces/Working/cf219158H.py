a,b = map(float,input().split())
div = a/b
last = f"{div:.1f}"
if int(last[2:]) >= 5:
    r = int(last[:1])+1
elif int(last[2:]) < 5:
    r = int(last[:1])
f = last[:1]
if float(last) != 1:
    c = int(last[:1])+1
elif float(last) == 1:
    c = int(last[:1])
print(f"floor {a:.0f} / {b:.0f} = {f}\nceil {a:.0f} / {b:.0f} = {c}\nround {a:.0f} / {b:.0f} = {r:.0f}")