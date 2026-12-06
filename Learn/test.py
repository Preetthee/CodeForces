vertices = 5

edges = [
    [0, 1, 1],
    [1, 2, 2],
    [0, 2, 3],
    [2, 3, 4],
    [3, 4, 5],
    [1, 4, 6]
]

mst = []

parent = [0,1,2,3,4]

total_weight = 0

for u,v,weight in edges:
    rootU = u
    if parent[rootU] != rootU:
        rootU = parent[rootU]

    rootV = v
    if parent[rootV] != rootV:
        rootU = parent[rootU]

    if rootU != rootV:
        mst.append(u,v,weight)

        total_weight += weight

        parent[rootV] = rootU

    if len(mst)== vertices-1:
        break