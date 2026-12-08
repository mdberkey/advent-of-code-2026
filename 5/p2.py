import sys

with open("input") as f:
    buttons = f.readline().strip().split("] [")
    buttons[0] = buttons[0][1:]
    buttons[-1] = buttons[-1][:-1]

    def x_to_y(num, x, y):
        str_res = ""
        for d in str(num):
            if d == x:
                d = y
            str_res += d
        return int(str_res)

    def bksp(num):
        str_num = "".join([c for c in str(num)][:-1])
        if str_num == "":
            return 0
        return int(str_num)

    def exec_cmd(num, cmd):
        if cmd[0] == "*":
            return num * int(cmd[1:])
        elif cmd[0] == "/":
            return num // int(cmd[1:])
        elif "->" in cmd:
            x, y = cmd.split("->")
            return x_to_y(num, x, y)
        elif cmd == "oct":
            return int(format(num, "o"))
        elif cmd == "bksp":
            return bksp(num)
        else:
            return int(str(num) + cmd)

    sys.setrecursionlimit(5000)
    seen = set()

    def dfs(num):
        if num > 9999 or num in seen:
            return

        seen.add(num)

        for cmd in buttons:
            dfs(exec_cmd(num, cmd))

    dfs(0)

    print(sum(seen))
