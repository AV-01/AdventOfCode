lines = [list(map(int,x.split(','))) for x in open('input.txt').read().split('\n')]
w,h = max([x[0] for x in lines])+1, max([x[1] for x in lines])+1

from collections import deque

# this solution takes FOREVER cus i'm doing a BFS search like SEVERAL times.... so yeah.... just wait for it to hit!
# NOT ONLY THAT but this question punishes naive approaches(like this one) by making it one of the late ones
# so u end up iterating through the whole thing!!! wow!!!

# UPDATE: so yeah i just iterated in reverse order... that was so much faster!
# we just find the first maze that has a solution, then go to the one right before
# this works way better, but only because i know for certain this guy is going to make it one of the later ones
# in reality, this solution still sucks.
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

map = [[0]*w for _ in range(h)]
counter = 0
LIMIT = len(lines)-1
for x,y in lines:
    if not counter < LIMIT:break
    map[y][x] = 1
    counter +=1

start = (0, 0)  # Top-left corner
end = (w-1, h-1)  # Bottom-right corner

shortest_path = solve_maze(map, start, end)
while shortest_path == None:
    LIMIT -=1
    map = [[0]*w for _ in range(h)]
    counter = 0
    for x,y in lines:
        if not counter < LIMIT:break
        map[y][x] = 1
        counter +=1
    shortest_path = solve_maze(map, start, end)
# print(LIMIT)
# print("Shortest Path:", len(shortest_path)-1)
print(f"{lines[LIMIT][0]},{lines[LIMIT][1]}")
# for m in map:
#     for char in m:
#         if char == 0:
#             print(".",end="")
#         else:
#             print("#", end="")
#     print()