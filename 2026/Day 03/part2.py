lines = open('input.txt').read().strip().splitlines()

lines = [[x for x in y] for y in lines]

rows = len(lines)
cols = len(lines[0])

def get_value(row, col):
    if 0 <= row < rows and 0 <= col < cols:
        return lines[row][col]
    return '.'

ans = 0
points = []
for row in range(rows):
    for col in range(cols):
        if get_value(row, col) == "#":
            points.append((row, col))

from itertools import combinations

for (r1, c1), (r2, c2) in combinations(points, 2):
    dr, dc = r2 - r1, c2 - c1
    if (r1 - dc, c1 + dr) in points and (r2 - dc, c2 + dr) in points:
        ans += 1
    if (r1 + dc, c1 - dr) in points and (r2 + dc, c2 - dr) in points:
        ans += 1
print(ans/4)

# side note: not fast at all! it's like O(n^2) lmao
# i decided to let it run, and since the input is like n = 141,
# i decided wtv maybe it's js small enough to pass
# and it works if u wait 20-30 seconds
# yay
# older me pls fix