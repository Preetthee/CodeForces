x,y = map(int, input().split())
arr = input().split()
count = 0
for num in arr:
    if int(num) >= int(arr[y-1]) and int(num) != 0:
        count+=1
print(count)