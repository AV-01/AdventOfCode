# Data loading junk:

lines = []

with open('input.txt', 'r') as f:
    for line in f:
        lines.append(line.replace("\n", ""))

grid = lines[:lines.index("")]

temp = lines[lines.index("")+1:]
movement = ""
for a in temp:
    for char in a:
        movement += char

# Getting box and robot locations
# always store it in (row, col)
robot_pos = None
box_pos = set()
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == "@":
            robot_pos = (r, c)
        elif ch == "O":
            box_pos.add((r, c))

dirs = {'^':(-1,0), 'v':(1,0), '<':(0,-1), '>':(0,1)}

for move in movement:
    if move not in dirs:
        continue
    dr, dc = dirs[move]
    r, c = robot_pos
    nr, nc = r+dr, c+dc

    # 1) hit a wall?
    if grid[nr][nc] == "#":
        continue

    # 2) empty cell → just walk
    if (nr, nc) not in box_pos:
        robot_pos = (nr, nc)
        continue

    # 3) pushing a box
    br, bc = nr+dr, nc+dc
    # only push if br,bc is not a wall *and* not another box
    if grid[br][bc] != "#" and (br, bc) not in box_pos:
        # move robot
        robot_pos = (nr, nc)
        # move the box
        box_pos.remove((nr, nc))
        box_pos.add((br, bc))
    # else: push fails → nothing moves

# compute and print the GPS‐sum
gps_sum = sum(100*r + c for (r, c) in box_pos)
print("Sum of GPS coordinates:", gps_sum)