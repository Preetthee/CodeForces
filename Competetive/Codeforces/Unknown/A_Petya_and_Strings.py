a = input().strip()
b = input().strip()
if a.lower() < b.lower():
    print(-1)
elif a.lower() > b.lower():
    print(1)
else:
    print(0)