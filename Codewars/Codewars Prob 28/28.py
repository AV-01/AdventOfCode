from collections import deque

lines = []
with open("input.txt", "r") as f:
    for line in f:
        lines.append(line.replace("\n",""))

maze = lines[2:]
m = []
start = (0,0) # Location of truck
end = (0,0) # Location of drop off


for row in range(len(maze)):
    a = []
    for col in range(len(maze[0])):
        if maze[row][col] == "-":
            a.append(0)
        elif maze[row][col] == "W":
            a.append(1)
        elif maze[row][col] == "T":
            a.append(0)
            start = (row, col)
        elif maze[row][col] == "D":
            a.append(0)
            end = (row,col)
    m.append(a)
# print(m)
def solve_maze(maze, start, end):
    directions = [(0,1), (0,-1), (1,0), (-1,0)]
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
            # print(current_pos)
            new_pos = (current_pos[0] + direction[0], current_pos[1] + direction[1])
            if 0 <= new_pos[0] < len(maze) and 0<=new_pos[1]<len(maze[0]) and maze[new_pos[0]][new_pos[1]] == 0:
                queue.append((new_pos,path+[new_pos]))


# print(start)
print(len(solve_maze(m, start, end)) - 1)
# print(end)