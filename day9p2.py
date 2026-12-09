import sys
sys.setrecursionlimit(10000)   # solve() calls itself a lot; raise Python's limit

# ---------- Rulebook tables (same as part 1) ----------
CONNECTS = {"|": "NS", "-": "EW", "F": "SE", "7": "SW", "L": "NE", "J": "NW"}
STEP = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}
OPPOSITE = {"N": "S", "S": "N", "E": "W", "W": "E"}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

# ---------- Read the board ----------
with open("day9puzzle.txt") as f:
    grid = f.read().splitlines()

# ---------- Setup: a set of possible shapes for every tile (same as part 1) ----------
options = {}
for r in range(len(grid)):
    for c in range(len(grid[0])):
        ch = grid[r][c]
        if ch == "#":
            continue
        elif ch == ".":
            options[(r, c)] = set(CONNECTS)
        else:
            options[(r, c)] = {ch}


# ---------- fits: same idea as part 1 ----------
# Change from part 1: it takes the board as an argument (board) instead of
# always using the global "options". Each guess works on its own copy of the board.
def fits(board, r, c, shape):
    for d in "NSEW":
        dr, dc = STEP[d]
        neighbor = (r + dr, c + dc)
        i_connect = d in CONNECTS[shape]

        if neighbor not in board:          # edge of the board or a "#"
            if i_connect:
                return False
            continue

        agree = False
        for u in board[neighbor]:
            they_connect = OPPOSITE[d] in CONNECTS[u]
            if they_connect == i_connect:
                agree = True
        if not agree:
            return False
    return True


# ---------- cross_off: part 1's crossing-off loop, made faster ----------
# Part 1 re-checked EVERY tile on every pass. Here we keep a "to check" set:
# when a tile loses a shape, only its 4 neighbors could be affected,
# so only those get re-checked. Same answer, much less work.
# Returns False if any tile runs out of shapes (a contradiction = bad guess).
def cross_off(board):
    to_check = set(board)                  # start by checking every tile once
    while to_check:
        pos = to_check.pop()               # take any tile out of the set
        r, c = pos
        keep = {shape for shape in board[pos] if fits(board, r, c, shape)}

        if len(keep) == 0:
            return False                   # no shape works here -> contradiction

        if keep != board[pos]:
            board[pos] = keep
            for d in "NSEW":               # neighbors might be affected now
                dr, dc = STEP[d]
                neighbor = (r + dr, c + dc)
                if neighbor in board:
                    to_check.add(neighbor)
    return True


# ---------- no_small_loops: the "one big loop" rule ----------
# Follow every decided connection, grouping connected tiles together.
# If a connection joins two tiles that are ALREADY in the same group,
# that closes a loop. That's only OK if the loop includes every tile.
def no_small_loops(board):
    group = {pos: pos for pos in board}    # every tile starts as its own group

    def leader(pos):                       # find which group a tile belongs to
        while group[pos] != pos:
            group[pos] = group[group[pos]]   # shortcut: point closer to the leader (keeps this fast)
            pos = group[pos]
        return pos

    for pos, shapes in board.items():
        if len(shapes) != 1:
            continue                       # only use tiles we're sure about
        shape = list(shapes)[0]
        r, c = pos
        for d in "SE":                     # only look down and right, so each connection counts once
            if d in CONNECTS[shape]:
                dr, dc = STEP[d]
                neighbor = (r + dr, c + dc)
                a = leader(pos)
                b = leader(neighbor)
                if a == b:
                    # a loop just closed; is it the WHOLE board?
                    size = sum(1 for p in board if leader(p) == a)
                    if size != len(board):
                        return False       # a small loop -> bad guess
                else:
                    group[a] = b           # merge the two groups
    return True


# ---------- solve: guess and check (backtracking) ----------
def solve(board):
    # 1. cross off everything we can; bail out if it breaks
    if not cross_off(board):
        return None
    # 2. make sure we haven't closed a small loop
    if not no_small_loops(board):
        return None

    # 3. find tiles that are still undecided
    undecided = [pos for pos in board if len(board[pos]) > 1]
    if not undecided:
        return board                       # every tile decided -> solved!

    # 4. pick the undecided tile with the FEWEST options (fewest guesses to try)
    pos = min(undecided, key=lambda p: len(board[p]))

    # 5. try each shape for that tile
    for shape in board[pos]:
        guess = {p: set(s) for p, s in board.items()}   # copy the board so we can undo
        guess[pos] = {shape}                            # pencil in the guess
        result = solve(guess)                           # keep going from here (recursion)
        if result is not None:
            return result                               # it worked all the way down
        # otherwise: this guess failed, the loop tries the next shape

    return None                            # no shape worked -> an earlier guess was wrong


# ---------- run it ----------
solved = solve(options)

total = 0
for (r, c), s in solved.items():
    shape = list(s)[0]
    total += COST[shape] * (1 + r + 1000 * c)
print(total)
