import math 

### Part 1 
def MostCommonId():

    with open("day1_input.txt") as f:
        ids = [int(line) for line in f if line.strip()]    
        counts = {}

    for i in ids:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1

    top = sorted(counts, key=counts.get, reverse=True)[:3]
    
    result = 1 
    for n in top:
        result = result * n
    
    print(counts)
    print(top)
    print(result)
MostCommonId()

## Part 2
def LeastCommonId():

    with open("day1_input.txt") as f:
        ids = [int(line) for line in f if line.strip()]    
        counts = {}

    for i in ids:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1

    bottom = sorted(counts, key=counts.get)[:3]
    
    result = 1 
    for n in bottom:
        result = result * n
    
    print(counts)
    print(bottom)
    print(result)
LeastCommonId()

