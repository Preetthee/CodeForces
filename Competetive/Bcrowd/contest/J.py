a,b,c,d = map(int, input().split())
sumA = [a,b]
sumA.sort(reverse=True)
a,b = sumA
sumB = [c,d]
sumB.sort(reverse=True)
c,d = sumB
if (a-b)>(c-d):
    print("Second")
elif (a-b)<(c-d):
    print("First")
elif (a-b)==(c-d):
    print("Both")