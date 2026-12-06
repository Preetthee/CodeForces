a,b = map(int, input().split())
num = [a,b]
num.sort(reverse=True)
a,b = num
if a%b==0:
    print("Multiples")
else:
    print("No Multiples")