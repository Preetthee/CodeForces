x = int(input())
if x%2 == 0:
    reqSum = (x/2)
elif x%2 != 0:
    reqSum = ((x+1)/2)*-1
print(f"{reqSum:.0f}")