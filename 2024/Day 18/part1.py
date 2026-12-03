lines = [list(map(int,x.split(','))) for x in open('input.txt').read().split('\n')]
w,h = max([x[0] for x in lines])+1, max([x[1] for x in lines])+1
map = [[0]*w for _ in range(h)]
counter = 0
LIMIT = 1024
for x,y in lines:
    if not counter < LIMIT:break
    map[y][x] = 1
    counter +=1


from collections import deque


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
                queue.append((new_pos, path+[current_pos]))
    return None


start = (0, 0)  # Top-left corner
end = (w-1, h-1)  # Bottom-right corner

shortest_path = solve_maze(map, start, end)
print(len(shortest_path)-1)

# for m in map:
#     for char in m:
#         if char == 0:
#             print(".",end="")
#         else:
#             print("#", end="")
#     print()