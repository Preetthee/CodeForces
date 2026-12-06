
# Number of vertices
vertices = 5

# Adjacency matrix
graph = [
    [0, 1, 3, 0, 0],
    [1, 0, 2, 0, 6],
    [3, 2, 0, 4, 0],
    [0, 0, 4, 0, 5],
    [0, 6, 0, 5, 0]
]

# Track visited vertices
visited = [False] * vertices

# Start from vertex 0
visited[0] = True

mst = []
total_weight = 0

# MST needs exactly V-1 edges
for _ in range(vertices - 1):

    min_weight = float('inf')

    # Store the selected edge
    start = -1
    end = -1

    # Check all visited vertices
    for i in range(vertices):

        if visited[i]:

            # Check all possible destinations
            for j in range(vertices):

                # Find the smallest edge leading
                # to an unvisited vertex
                if graph[i][j] != 0 and not visited[j]:

                    if graph[i][j] < min_weight:

                        min_weight = graph[i][j]
                        start = i
                        end = j

    # Select the smallest edge
    if end != -1:

        mst.append([start, end, min_weight])
        total_weight += min_weight

        # Mark the new vertex as visited
        visited[end] = True


# Display MST
print("Minimum Spanning Tree:")

for edge in mst:
    print(edge[0], "--", edge[1], "=", edge[2])

print("Total Weight:", total_weight)
