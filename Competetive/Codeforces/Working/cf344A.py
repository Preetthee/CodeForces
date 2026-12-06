n = int(input())
arr = []
count = 0
for i in range(n):
    x = int(input())
    arr.append(x)
for j in range(len(arr)-1):
    if arr[j] != arr[j+1]:
        count+=1
print(count+1)