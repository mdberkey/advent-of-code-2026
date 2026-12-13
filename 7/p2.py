import re
import numpy as np
from pathlib import Path
from scipy.linalg import lstsq, null_space

# Needed a LOT of help with this one T_T
rules = []
names = set()

for line in Path("7/input").read_text().splitlines():
    if not line.strip():
        continue

    if m := re.fullmatch(r"(\w+) is at ([+-]?\d+),([+-]?\d+)", line):
        name, x, y = m.groups()
        rules.append(("at", name, int(x), int(y)))
        names.add(name)

    elif m := re.fullmatch(
        r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line
    ):
        name, dx, dy, ref = m.groups()
        rules.append(("from", name, int(dx), int(dy), ref))
        names.update((name, ref))

    elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        name, left, right = m.groups()
        rules.append(("between", name, left, right))
        names.update((name, left, right))

ids = {name: i for i, name in enumerate(sorted(names))}

A = np.zeros((len(rules), len(names)))
B = np.zeros((len(rules), 2))

for r, rule in enumerate(rules):
    if rule[0] == "at":
        _, name, x, y = rule
        A[r, ids[name]] += 1
        B[r] = [x, y]
    elif rule[0] == "from":
        _, name, dx, dy, ref = rule
        A[r, ids[name]] += 1
        A[r, ids[ref]] -= 1
        B[r] = [dx, dy]
    elif rule[0] == "between":
        _, name, left, right = rule
        A[r, ids[name]] += 2
        A[r, ids[left]] -= 1
        A[r, ids[right]] -= 1

solution, _, _, _ = lstsq(A, B, cond=1e-12)
ns = null_space(A, rcond=1e-12)
x = ids["X"]

print(f"{round(solution[x, 0])},{round(solution[x, 1])}")
