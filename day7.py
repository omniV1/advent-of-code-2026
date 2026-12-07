import numpy as np 

with open('day7puzzle.txt') as f:
    lines = f.read().splitlines()

rules = { }
names = set()
rows = []
right_x = []
right_y = []

for line in lines:
    name = line.split()[0]
    rules[name] = line

print(rules["SHOVEL"])

def where(name):
    words = rules[name].split()

    if words[2] == "at":
       x, y =  words[3].split(",")
       return int(x), int(y)
        
    elif words[3] == "from":
        dx, dy = words[2].split(',')
        x,y = where(words[4])

        return x + int(dx) , y + int(dy)

    else:
        x1, y1 = where(words[3])
        x2,y2 = where(words[5])
        return (x1 + x2) // 2, (y1 + y2) // 2
print(where("SHOVEL"))

for line in lines:
    words = line.split()
    names.add(words[0])
    if words[2] == "between":
        names.add(words[3])
        names.add(words[5])
    elif words[3] == "from":
        names.add(words[4])

names = sorted(names)

col = {name: i for i, name in enumerate(names)}

for line in lines:
    words = line.split()
    row = [0] * len(names)

    if words[2] == "at":
        x,y = words[3].split(",")
        row[col[words[0]]] = 1
        right_x.append(int(x))
        right_y.append(int(y))

    elif words[3] == "from":
        dx, dy = words[2].split(",")
        row[col[words[0]]] = 1
        row[col[words[4]]] = -1
        right_x.append(int(dx))
        right_y.append(int(dy))

    else:
        row[col[words[0]]] = 2
        row[col[words[3]]] -= 1
        row[col[words[5]]] -= 1
        right_x.append(0)
        right_y.append(0)

    rows.append(row)

A = np.array(rows, dtype=float)
sol_x = np.linalg.lstsq(A, np.array(right_x, dtype=float), rcond=None)[0]
sol_y = np.linalg.lstsq(A, np.array(right_y, dtype=float), rcond=None)[0]

i = col["X"]
print(round(sol_x[i]), round(sol_y[i]))
