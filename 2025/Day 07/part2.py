lines = [[a for a in x] for x in open('input.txt').read().split("\n")]
w = len(lines[0])
h = len(lines)
s = lines[0].index("S")
split = 0
counts = [[0 for _ in range(w)] for _ in range(h)]
counts[0][s] = 1
for y in range(h-1):
    for x in range(w):
        if counts[y][x] == 0:
            continue
        if lines[y+1][x] == ".":
            counts[y+1][x] += counts[y][x]
        if lines[y+1][x] == "^":
            if lines[y+1][x+1] == ".":
                counts[y+1][x+1] += counts[y][x]
            if lines[y+1][x-1] == ".":
                counts[y+1][x-1] += counts[y][x]
print(sum(counts[-1]))