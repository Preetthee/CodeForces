n = int(input())
a = [5,4,3,2,1]
count = 0
for i in range(5):
    if n <= 0:
        break
    elif n >= a[i]:
        count += n // a[i]
        n %= a[i]
print(count)