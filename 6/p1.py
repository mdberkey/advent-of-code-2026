from collections import defaultdict

with open("input") as f:
    lines = [l.strip() for l in f]
    graph = defaultdict(list)

    def add_conn(n1, n2):
        if n1 == n2:
            return
        if n2 not in graph[n1]:
            graph[n1].append(n2)
        if n1 not in graph[n2]:
            graph[n2].append(n1)
 
    for l in lines:
        if "," not in l:
            n1, n2 = l.split("-")
            add_conn(n1, n2)
        else:
            ns = l.split(",")
            n1 = ns[0]
            ns = ns[1:]
            n1, n2 = n1.split("-")
            ns.append(n2)

            for n in ns:
                add_conn(n1, n)

    edges = set()
    for node, neighbors in graph.items():
        if len(neighbors) < 4:
            edges.add(node)

    while True:
        new_edges = set()
        for node in edges:
            for neigh in graph[node]:
                if neigh not in edges and neigh not in new_edges:
                    new_edges.add(neigh)
        if len(new_edges) == 1:
            break
        edges = edges.union(new_edges)

    print(new_edges.pop())
