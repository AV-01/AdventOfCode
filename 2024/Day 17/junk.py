import sys

# Get current recursion limit
# current_limit = sys.getrecursionlimit()
# print(f"Current recursion limit: {current_limit}")    


def find_all_paths_dfs(maze, start, end, path=None, all_paths=None):
    if path is None:
        path = []
    if all_paths is None:
        all_paths = []

    path = path + [start]

    if start == end:
        all_paths.append(path)
        return

    x, y = start
    possible_moves = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

    for move_x, move_y in possible_moves:
        if 0 <= move_x < len(maze) and 0 <= move_y < len(maze[0]) and maze[move_x][move_y] == 0 and (move_x, move_y) not in path:
            find_all_paths_dfs(maze, (move_x, move_y), end, path, all_paths)

    return all_paths

lines = []
with open('input.txt', 'r') as f:
    for line in f:
        lines.append(line)

maze = []
start = (0, 0)
end = (3, 3)
for row in range(len(lines)):
    temp = []
    for col in range(len(lines[row])):
        if lines[row][col] == "#":
            temp.append(1)
        elif lines[row][col] == ".":
            temp.append(0)
        elif lines[row][col] == "S":
            temp.append(0)
            start = (row, col)
        elif lines[row][col] == "E":
            temp.append(0)
            end = (row, col)
    maze.append(temp)

# print(maze)
# print(start)
# print(end)
# Example usage:
# maze = [
#     [0, 1, 0, 0],
#     [0, 0, 0, 0],
#     [1, 0, 1, 0],
#     [0, 0, 0, 0]
# ]
#
# start = (0, 0)
# end = (3, 3)

all_paths = find_all_paths_dfs(maze, start, end)
print(all_paths)
# if all_paths:
#     for path in all_paths:
#         print(path)
# else:
#     print("No paths found.")

