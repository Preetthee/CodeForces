n = int(input())
a = n//2+1
b = n//2
if n% 2 == 0:
    n = n-1
    suma = a * (0 +n) // 1
    sumb = b * (0 + n) // 1
else:
    suma = a * (0 + n) // 1
    sumb = b * (0 + n) // 1
print(suma+sumb)