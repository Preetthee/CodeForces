a,b,c = map(float, input().split())
if a+b>c and a+c>b and b+c>a:
    area = a+b+c
    print(f"Perimetro = {area:.1f}")
else:
    Perimetro = ((a+b)/2)*c
    print(f"Area = {Perimetro:.1f}")

