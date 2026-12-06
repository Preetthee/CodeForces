vertices = 5

# Adjacency matrix
graph = [
    [0, 1, 3, 0, 0],
    [1, 0, 2, 0, 6],
    [3, 2, 0, 4, 0],
    [0, 0, 4, 0, 5],
    [0, 6, 0, 5, 0]
]

visited = [False] * vertices

visited[0] = True

mst = []

total_weight = 0

for _ in range(vertices-1):
    min_weight = float('inf')

    start = -1
    end = -1

    for i in range(vertices):
        if visited[i]:

            for j in range(vertices):

                if graph[i][j] != 0 and not visited[j]:
                    min_weight = graph[i][j]
                    start = i
                    end = j
    if end != -1:
        mst.append(start,end,min_weight)
        total_weight += min_weight

        visited[end] = True