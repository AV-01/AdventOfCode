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
                queue.append((new_pos, path+[new_pos]))
    return None

maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)  # Top-left corner
end = (4, 4)  # Bottom-right corner

shortest_path = solve_maze(maze, start, end)
print("Shortest Path:", shortest_path)