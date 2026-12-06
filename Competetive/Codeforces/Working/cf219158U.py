x = float(input())
if x%1 == 0:
    print(f"int {x:.0f}")
else:
    count = len(f"{int(x)}")
    y = f"{x}"
    print(f"float {y[:count]} 0{y[count:]}")