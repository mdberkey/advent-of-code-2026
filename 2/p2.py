from collections import Counter

with open("input") as f:
    cmds = f.readline().strip()

    char_map = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }

    counts = Counter(cmds)

    new_cmds = ""
    for char in "rvbgyo":
        new_cmds += "".join(char * counts[char])

    curr = 0
    res = 0
    for char in new_cmds:
        next = char_map[char]
        if curr < next:
            res += next - curr
        else:
            res += (5 - curr) + next + 1
        curr = next

    print(res)