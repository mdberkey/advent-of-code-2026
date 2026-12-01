from collections import defaultdict

with open("input") as f:
    seen = defaultdict(int)
    for line in f:
        seen[int(line.strip())] += 1

    sorted_seen = sorted(seen.items(), key=lambda x:x[1])
    print(sorted_seen[0][0] * sorted_seen[1][0] * sorted_seen[2][0])