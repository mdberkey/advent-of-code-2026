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
    corners = set()
    for node, neighbors in graph.items():
        if len(neighbors) < 4:
            edges.add(node)
        if len(neighbors) < 3:
            corners.add(node)

    curr = corners.pop()
    relative_coords = {curr : (0, 0)}
    row = [curr]

    while True:
        curr = next(n for n in graph[curr]
                    if n not in relative_coords and len(graph[n]) <= 3)
        relative_coords[curr] = (0, len(row))
        row.append(curr)
        if len(graph[curr]) == 2:
            break

    r = 1
    while True:
        new_row = []
        for c, light in enumerate(row):
            below = [n for n in graph[light] if n not in relative_coords]
            if not below:
                break
            relative_coords[below[0]] = (r, c)
            new_row.append(below[0])
        if not new_row:
            break
        row = new_row
        r += 1

    transforms = [
        lambda r, c: (r, c),
        lambda r, c: (r, -c),
        lambda r, c: (-r, c),
        lambda r, c: (-r, -c),
        lambda r, c: (c, r),
        lambda r, c: (c, -r),
        lambda r, c: (-c, r),
        lambda r, c: (-c, -r),
    ]

    for T in transforms:
        p1 = T(*relative_coords['1'])
        p2 = T(*relative_coords['2'])
        p3 = T(*relative_coords['3'])
        if (p2[0]-p1[0], p2[1]-p1[1]) == (-18, 29) and \
           (p3[0]-p1[0], p3[1]-p1[1]) == (9, 5):
            t = T(*relative_coords['2026'])
            x = t[0] - p1[0] + 47
            y = t[1] - p1[1] + 30
            print(x, y)
            break
