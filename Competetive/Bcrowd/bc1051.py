x = float(input())
if x <= 2000.00:
    print("Isento")
elif x <= 3000.00:
    y = x - (2000)
    v = (y*(8/100))
    print(f"R$ {v:.2f}")
elif x <= 4500.00:
    y = x - (3000)
    v = (1000*(8/100)+(y*(18/100)))
    print(f"R$ {v:.2f}")
elif x > 4500.00:
    y = x - (4500)
    v = (1000*(8/100))+(1500*(18/100))+(y*(28/100))
    print(f"R$ {v:.2f}")