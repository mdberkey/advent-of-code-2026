with open("input") as f:
    lines = [l.strip() for l in f]
    grid = [list(line) for line in lines]

    def count_squares(r, c):
        num = 0
        max_sqr = min(len(grid) - r, len(grid[0]) - c)

        for i in range(1, max_sqr):
            if grid[r+i][c+i] == "#" and grid[r+i][c] == "#" and grid[r][c+i] == "#":
                num += 1

        return num

    res = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "#":
                res += count_squares(r, c)

    print(res)
