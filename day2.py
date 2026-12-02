def Robot():
    colors = "roygbv"
    with open("day2_input.txt") as f:
        program = f.read().strip()

    position = 0         # robot starts at red, what number is that?
    total = 0           # distance traveled so far

    for letter in program:
        target = colors.index(letter)   # turns 'b' into 4, etc.
        step = (target - position) % 6                  # distance from position to target
        # handle the same-color case here
        if step == 0:
            step = 6
        total += step
        position = target           # where is the robot now?

    print(total)

Robot()

# Part 2

def Robot2():
    colors = "roygbv"
    program = "rybryb"
    counts = {}
    with open("day2_input.txt") as f:
        program = f.read().strip()
    for i in program:
    # counting loops
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1

        print(counts)
    position = 0
    total = 0

    for step in range(len(program)):        # once per letter
        for d in range(6, 0, -1):           # try 6, 5, 4, 3, 2, 1
            color = colors[(position + d) % 6]
            if color in counts and counts[color] > 0:
                total += d           # how far did we move?
                counts[color] -= 1        # used one up
                position = colors.index(color)              # where are we now?
                break                       # found the best, stop looking

    print(total)
Robot2()
