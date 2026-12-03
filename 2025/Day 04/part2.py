lines = [x for x in open('input.txt').read().split("\n")]
w = len(lines[0])
h = len(lines)
t = 0

lines2 = []
for line in lines:
    temp = []
    for char in line:
        temp.append(char)
    lines2.append(temp)


def is_paper_there(map, x, y):
    if x < 0 or x >= w or y < 0 or y >= h:
        return False
    if map[y][x] == "@":
        return True


def get_removable(map):
    to_return = []
    for x in range(0, w):
        for y in range(0, h):
            if not is_paper_there(map, x, y):
                continue
            found = 0
            # check adjacent spots
            found += 1 if is_paper_there(map, x + 1, y) else 0  # right
            found += 1 if is_paper_there(map, x - 1, y) else 0  # left
            found += 1 if is_paper_there(map, x, y + 1) else 0  # down
            found += 1 if is_paper_there(map, x, y - 1) else 0  # up
            # check diagonal spots
            found += 1 if is_paper_there(map, x + 1, y - 1) else 0  # top right
            found += 1 if is_paper_there(map, x - 1, y - 1) else 0  # top left
            found += 1 if is_paper_there(map, x + 1, y + 1) else 0  # bottom right
            found += 1 if is_paper_there(map, x - 1, y + 1) else 0  # bottom left

            if found < 4:
                to_return.append((x, y))
    return to_return


curr_removed = None
while curr_removed != 0:
    to_remove = get_removable(lines2)
    curr_removed = len(to_remove)
    for i in to_remove:
        lines2[i[1]][i[0]] = "."
        t += 1

print(t)
