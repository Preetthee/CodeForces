
vertices = 5

graph = [
    [0, 1, 3, 0, 0],
    [1, 0, 2, 0, 6],
    [3, 2, 0, 4, 0],
    [0, 0, 4, 0, 5],
    [0, 6, 0, 5, 0]
]

distance = [float('inf')] * vertices
visited = [False] * vertices

distance[0] = 0

for _ in range(vertices):

    min_distance = float('inf')
    current = -1

    # Find the unvisited vertex with the smallest distance
    for i in range(vertices):
        if not visited[i] and distance[i] < min_distance:
            min_distance = distance[i]
            current = i

    if current == -1:
        break

    visited[current] = True

    # Check all neighboring vertices
    for j in range(vertices):
        if graph[current][j] != 0 and not visited[j]:

            new_distance = distance[current] + graph[current][j]

            if new_distance < distance[j]:
                distance[j] = new_distance

print("Shortest distances from vertex 0:")

for i in range(vertices):
    print("Vertex", i, "=", distance[i])
