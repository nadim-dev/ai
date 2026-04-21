# -------- TREE + BFS + DFS + DIAGRAM --------

# Tree structure
tree = {
    1: [2, 3],
    2: [4, 5],
    3: [],
    4: [],
    5: []
}

GOAL = 5

# -------- BFS --------
def bfs(start):
    visited = set()
    queue = [start]
    path = []

    while queue:
        node = queue.pop(0)

        if node not in visited:
            visited.add(node)
            path.append(node)

            if node == GOAL:
                break

            for child in tree[node]:
                queue.append(child)

    return path


# -------- DFS --------
def dfs(node, visited, path):
    visited.add(node)
    path.append(node)

    if node == GOAL:
        return True

    for child in tree[node]:
        if child not in visited:
            if dfs(child, visited, path):
                return True

    return False


# -------- RUN SEARCH --------
bfs_path = bfs(1)

dfs_path = []
dfs(1, set(), dfs_path)

print("BFS Path:", bfs_path)
print("DFS Path:", dfs_path)


# -------- OPTIONAL: DRAW TREE --------

import networkx as nx
import matplotlib.pyplot as plt
G = nx.DiGraph()
# Add edges
for parent in tree:
    for child in tree[parent]:
        G.add_edge(parent, child)
# Tree layout (fixed positions)
pos = {
    1: (0, 2),
    2: (-1, 1),
    3: (1, 1),
    4: (-1.5, 0),
    5: (-0.5, 0)
}
# 🎯 Highlight only GOAL node (1-line trick)
node_colors = ["red" if n == GOAL else "lightblue" for n in G.nodes()]
nx.draw(G, pos, with_labels=True, node_size=2000, node_color=node_colors)
plt.title("Tree with Goal Node Highlighted")
plt.show()