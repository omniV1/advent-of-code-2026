CONNECTS = {"|": "NS", "-": "EW", "F": "SE", "7": "SW", "L": "NE", "J": "NW"}
STEP = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}
OPPOSITE = {"N": "S", "S": "N", "E": "W", "W": "E"}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

with open("day9puzzle.txt") as f:
    grid = f.read().splitlines()

options = {}

for r in range(len(grid)):
    for c in range(len(grid[0])):
        ch = grid[r][c]
        if ch == "#":
            continue 
        elif ch == ".":
            options[(r,c)] = set(CONNECTS)
        else:
            options[(r,c)] = {ch}

print(options)

def fits(r,c,shape):
    for d in "NSEW":
        dr,dc = STEP[d]
        neighbor = (r + dr , c + dc)
        i_connect = d in CONNECTS[shape]

        if neighbor not in options:
            if i_connect:
                return False
            continue

        agree = False
        for u in options[neighbor]:
            they_connect = OPPOSITE[d] in CONNECTS[u]
            if they_connect == i_connect:
                agree = True 
        if not agree:
            return False
    return True

changed = True
while changed:
    changed = False
    for pos in options:
        r,c = pos
        keep = {shape for shape in options[pos] if fits(r,c,shape)}
        if keep != options[pos]:
            options[pos] = keep
            changed = True

total = 0 
for (r,c), s in options.items():
    if len(s) == 1:
        shape = list(s)[0]
        total += COST[shape] * (1 + r + 1000 * c)
print(total)
