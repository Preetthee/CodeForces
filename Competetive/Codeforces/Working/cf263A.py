arr = []
for i in range(5):
    x = list(map(int, input().split()))
    arr.append(x)
for i in range(5):
    for j in range(5):
        if arr[i][j] == 1:
            rowMax = i
            columnMax = j
            break
moves = abs(rowMax-2)+abs(columnMax-2)
print(moves)