def distance_from(start):
    dist = {start:0}
    current = {start}
    level = 0

    while current:
        level += 1
        next_level = set()
        
        for light in current:
            for neighbor in connections[light]:
                if neighbor not in dist:
                    dist[neighbor] = level
                    next_level.add(neighbor)
        current = next_level

    return dist 


with open("day6puzzle.txt") as f:
    lines = f.read().split()

connections = {} 

for line in lines:
    light,rest = line.split("-")

    for neighbor in rest.split(","):

        if light not in connections:
            connections[light] = set()
        connections[light].add(neighbor)

        if neighbor not in connections:
            connections[neighbor] = set()
        connections[neighbor].add(light)
print(connections)

current = set()
corners = set()

for light in connections:
    if len(connections[light]) < 4:
        current.add(light)

for light in connections:

    if len(connections[light]) == 2:
        corners.add(light)

A = sorted(corners)[0]
distA = distance_from(A)

for corner in sorted(corners):

    if distA[corner] == 40:
        B = corner

distB = distance_from(B)

pos = {}  

for light in connections:
    c = (distA[light] - distB[light] + 40) // 2 
    r = distA[light] - c 
    pos[light] = (r,c)
print(pos['215'])


print(len(current))

seen = set(current)

while current:
    last = current
    next_level = set()

    for light in current:

        for neighbor in connections[light]:
            next_level.add(neighbor)

    current = next_level - seen

    seen.update(current)
print(last)

for light in ["1", "2", "3", "2026"]:
    print(light, pos[light])

