lines = open('input.txt').read().split('\n')
w = len(lines[0])
h = len(lines)
num_xmas = 0

for x in range(1, w-1):
    for y in range(1, h-1):
        if lines[y][x] != "A":
            continue
        diagonal1 = (lines[y-1][x-1] == "M" and lines[y+1][x+1] == "S") or (lines[y-1][x-1] == "S" and lines[y+1][x+1] == "M")
        diagonal2 = (lines[y+1][x-1] == "M" and lines[y-1][x+1] == "S") or (lines[y+1][x-1] == "S" and lines[y-1][x+1] == "M")
        if diagonal1 and diagonal2:
            num_xmas += 1

print(num_xmas)