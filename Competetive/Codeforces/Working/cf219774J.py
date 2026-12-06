x = int(input())
a = list(map(int, input().split()))
a = sorted(a)
count = 0
for i in a:
    if i == a[0]:
        count+=1
if count%2 != 0:
    print("Lucky")
elif count%2 == 0:
    print("Unlucky")