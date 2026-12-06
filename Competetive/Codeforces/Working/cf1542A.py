n = int(input())
for i in range(n):
    x = int(input())
    y = list(set(list(map(int, input().split()))))
    for j in range(0,len(y)-1,2):
        if len(y)%2 == 0:
            if (y[j] + y[j+1]) % 2 != 0:
                out = "Yes"
            else:
                out = "No"
                break
    print(out)