lines = [y for y in open('input.txt').read().split('\n')]
w,h = len(lines[0]), len(lines)
maze = [[0]*w for _ in range(h)]
from collections import deque
S = (0,0)
E = (0,0)
for r in range(h):
    for c in range(w):
        if lines[r][c] == "#": maze[r][c] = 1
        elif lines[r][c] == ".": maze[r][c] = 0
        elif lines[r][c] == "S":
            maze[r][c] = 0
            S = (r,c)
        else:
            maze[r][c] = 0
            E = (r,c)

# shortest path
def solve_maze(maze, start, end):
    directions = [(0,1), (1,0), (0,-1), (-1,0)]
    queue = deque([(start, [start])])
    visited = set()
    while queue:
        (current_pos, path) = queue.popleft()
        if current_pos == end:
            return path
        if current_pos in visited:
            continue
        visited.add(current_pos)

        for direction in directions:
            new_pos = (current_pos[0] + direction[0], current_pos[1] + direction[1])
            if 0<=new_pos[0]<len(maze) and 0<=new_pos[1]<len(maze[1]) and maze[new_pos[0]][new_pos[1]] == 0:
                queue.append((new_pos, path+[new_pos]))
    return None
shortest_path = solve_maze(maze, S, E)
# shortest_path.pop(0)
print("Shortest Path:", shortest_path)
no_cheat = len(shortest_path)
def get_manhattan_dist(coords1, coords2):
    return abs(coords1[0]-coords2[0]) + abs(coords1[1]-coords2[1])
dist_from_start = {pos:i for i,pos in enumerate(shortest_path)}
import itertools
T =0
for i in itertools.combinations(dist_from_start.keys(), r=2):
    if (x:=get_manhattan_dist(i[0], i[1])) <= 20:
        saved_time = abs(dist_from_start[i[0]] - dist_from_start[i[1]]) - x
        if saved_time >= 100:
            T+=1

print(T)