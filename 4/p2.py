
with open("input") as f:
    barcode = "".join([l.strip() for l in f])
    res = 0

    for l in range(1, len(barcode)):
        slots = ["" for i in range(len(barcode))]
        flag = True
        for i, char in enumerate(barcode):
            if char == "?":
                continue
            pos = i % l
            if slots[pos] == "":
                slots[pos] = char
            elif slots[pos] != char:
                flag = False
                break
        if flag:
            res = l
            break

    print(res)
    