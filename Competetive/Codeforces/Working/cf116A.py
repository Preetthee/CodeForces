x = int(input())
count = 0
arr = []
for i in range(x):
    a,b = map(int, input().split())
    count+= (-a+b)
    arr.append(count)
print(max(arr))