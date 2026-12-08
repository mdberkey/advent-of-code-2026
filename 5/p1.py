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

    res_set = set()
    for cmd in buttons:
        res_set.add(exec_cmd(0, cmd))

    for c1 in buttons:
        for c2 in buttons:
            res_set.add(exec_cmd(exec_cmd(0, c1), c2))

    for c1 in buttons:
        for c2 in buttons:
            for c3 in buttons:
                res_set.add(exec_cmd(exec_cmd(exec_cmd(0, c1), c2), c3))

    print(sum(res_set))
