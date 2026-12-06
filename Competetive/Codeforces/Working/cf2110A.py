t = int(input())
count=0
for i in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    if (max(arr)+min(arr))%2 != 0:
        while (max(arr)+min(arr))%2 != 0:
            if len(arr) != 2:
                break
            arr.remove(min(arr))
            count+=1
print(count)