with open("input") as f:
    lines = [l.strip() for l in f]
    grid = [list(line) for line in lines]

    def count_squares(r, c):
        num = 0
        rows = len(grid)
        cols = len(grid[0])

        for i in range(1, rows - r):
            for j in range(cols - c):
                if (
                    c - i >= 0
                    and c + j < cols
                    and r + i + j < rows
                    and grid[r+i][c+j] == "#"
                    and grid[r+j][c-i] == "#"
                    and grid[r+i+j][c+j-i] == "#"
                ):
                    num += 1
        return num

    res = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "#":
                res += count_squares(r, c)

    print(res)
