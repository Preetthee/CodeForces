n,k = map(int, input().split())
arr = input().split()
count = 0
k=k-1
p = arr[k]
for num in arr:
    if num >= p:
        count+=1
print(count+1)