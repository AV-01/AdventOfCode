lines = [[a for a in x] for x in open('input.txt').read().split("\n")]
w = len(lines[0])
h = len(lines)
s = lines[0].index("S")
lines[1][s] = "|"
split = 0
for y in range(1, h-1):
    for x in range(w):
        if lines[y][x] != "|":
            continue
        if lines[y+1][x] == ".":
            lines[y+1][x] = "|"
            continue
        if lines[y+1][x] == "^":
            split_happened = False
            if lines[y+1][x+1] == ".":
                lines[y+1][x+1] = "|"
                split_happened=True
            if lines[y+1][x-1] == ".":
                lines[y+1][x-1] = "|"
                split_happened = True
            if split_happened:
                split+=1

for l in lines:
    print("".join(l))
print(split)