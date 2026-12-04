# Day 4 advent-of-code-2026
def shortest(s):
    for p in range(1,len(s) + 1):
        works = True
        for k in range(p):
            group = s[k::p]
            colors = set(group.replace("?",""))
            if len(colors) > 1: 
                works = False
                break
        if works:
            return p
with open("adventpuzzleday4.txt") as f:
        barcodes = f.read().split()
giant= "".join(barcodes)
total = 0
for line in barcodes:
    total += shortest(line)

shortest(line)
print(total)
print(len(giant))
print(shortest(giant))
