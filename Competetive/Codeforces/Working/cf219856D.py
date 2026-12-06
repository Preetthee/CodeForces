a = c = input()
b = d = input()
c[0] = b[0]
d[0] = a[0]
print(f"{len(a)} {len(b)}\n{a+b}\n{c} {d}")