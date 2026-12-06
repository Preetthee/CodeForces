x = int(input())
for i in range(x):
    arraySize = int(input())
    for num in range(arraySize):
        arr = list(map(int, input().split()))
        print(arr)