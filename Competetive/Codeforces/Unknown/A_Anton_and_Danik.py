n = int(input())
a = input()
count = 0
for i in a:
    if i == "A":
        count += 1
if n % 2 == 0:
    if count > n // 2:
        print("Anton")
    elif count < n // 2:
        print("Danik")
    else:
        print("Friendship")
elif n % 2 == 1:
    if count >= n // 2 + 1:
        print("Anton")
    elif count < n // 2 + 1:
        print("Danik")
    else:
        print("Friendship")