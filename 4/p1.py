import math

with open("input") as f:
    barcodes = [l.strip() for l in f]
    
    res = 0

    def compare_strs(bc, string):
        if not string:
            return False
        while len(string) < len(bc):
            string += string
        
        for c1, c2 in zip(bc, string):
            if c1 == "?":
                continue
            elif c1 != c2:
                return False

        return True
    
    def get_min_inst(bc, curr, i):
        if i >= len(bc) - 1:
            return len(curr)
        elif compare_strs(bc, curr):
            return len(curr)
        elif bc[i+1] != "?":
            return get_min_inst(bc, curr + bc[i+1], i + 1)
        
       
        min_len = math.inf
        for char in "roygbv":
            min_len = min(min_len, get_min_inst(bc, curr + char, i + 1))

        return min_len

    for bc in barcodes:
        res += get_min_inst(bc, "", -1)

    print(res)
