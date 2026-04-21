def a_star(start, goal):
    open_set = {start}
    closed_set = set()

    g = {start: 0}
    parent = {start: start}

    h = {'S':5, 'A':3, 'B':4, 'C':2, 'D':6, 'G':0}

    graph = {
        'S': [('A',1), ('G',10)],
        'A': [('B',2), ('C',1)],
        'B': [('D',15)],
        'C': [('D',3), ('G',4)],
        'D': [('G',2)],
        'G': []
    }

    while open_set:
        n = min(open_set, key=lambda x: g[x] + h[x])

        if n == goal:
            path = []
            while parent[n] != n:
                path.append(n)
                n = parent[n]
            path.append(start)
            path.reverse()

            print("Path found:")
            for node in path:
                print("Node:", node, ", Fitness:", g[node] + h[node])

            print("Path:", path)
            print("Weight:", g[goal])
            return

        open_set.remove(n)
        closed_set.add(n)

        for m, w in graph[n]:
            if m not in open_set and m not in closed_set:
                open_set.add(m)
                parent[m] = n
                g[m] = g[n] + w
            elif g[m] > g[n] + w:
                g[m] = g[n] + w
                parent[m] = n
                open_set.add(m)

    print("Path does not exist")


# INPUT
start = input("Enter start node: ")
goal = input("Enter goal node: ")

a_star(start, goal)