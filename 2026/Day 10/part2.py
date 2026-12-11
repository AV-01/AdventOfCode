lines = open('input.txt').read().strip().splitlines()

mazes = []


# maze is the 2d list, start is a tuple(starting coor, third col is num steps, like (r, c, 0)), end_symbol is end symbol
def solve_maze(maze, start, end_symbol = "S"):
    moves = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    visited = set()
    queue = [start]

    solved = False
    while queue:
        cr, cc, cm = queue.pop(0)
        if not(0 <= cr < len(maze) and 0<=cc<len(maze[0])) or maze[cr][cc] == "#" or (cr,cc) in visited:
            continue
        if maze[cr][cc] == "S":
            return cm
        visited.add((cr, cc))
        for dr, dc in moves:
            r, c, m = cr + dr, cc + dc, cm + 1
            queue.append((r, c, m))



temp = []
for line in lines:
    if line == "":
        mazes.append(temp)
        temp = []
    else:
        temp.append(line)

mazes.append(temp)
# print(mazes)

def find_robots(maze):
    ans = []
    for r in range(len(maze)):
        for c in range(len(maze[0])):
            if maze[r][c] == "@":
                ans.append((r, c, 0))
    return ans

ans = 1

for maze in mazes:
    print(maze)
    robos = find_robots(maze)
    temp = 0
    for robo in robos:
        temp += solve_maze(maze, robo)
    ans *= temp

print(ans)