def treesearch():
    with open("adventday3puzzle.txt") as f:
        grid = f.read().split()
    
    count = 0

    for r in range(len(grid)):              # every row
        for c in range(len(grid[0])):          # every column
            if grid[r][c] != '#':
                continue # no tree here, can't be a top-left corner
            room_below =(len(grid) -1) -r 
            room_right = (len(grid[0]) -1) - c
            biggest = min(room_below,room_right)   # room below, room to the right
            for s in range(1, biggest + 1):
                if (grid[r][c + s] == '#' and
                    grid[r + s][c] == '#' and
                    grid[r + s][c+s] == '#'):
                    count += 1

    print(count)
treesearch()

# Part 2 
def treesearch2():
    with open("adventday3puzzle.txt") as f: 
        grid = f.read().split()
    rows = len(grid)
    cols = len(grid[0])

    def is_tree(row,col):
        return 0 <= row < rows and 0 <= col < cols and grid[row][col] == '#'

    count = 0 
    size = max(rows,cols)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != '#':
                continue
            for a in range(1,size):
                for b in range(0,size):
                    if(is_tree(r+b,c+a) and
                       is_tree(r+b-a,c+a+b)and
                       is_tree(r-a,c+b)):
                       count += 1
    print(count)
treesearch2()
