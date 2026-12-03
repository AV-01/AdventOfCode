lines = [x for x in open('input.txt').read().split("\n")]
w = len(lines[0])
h = len(lines)
print(lines)
t = 0  # t for total


def is_paper_there(x, y):
    if x < 0 or x >= w or y < 0 or y >= h:
        return False
    if lines[y][x] == "@":
        return True


for x in range(0, w):
    for y in range(0, h):
        if not is_paper_there(x, y):
            continue
        found = 0
        # check adjacent spots
        found += 1 if is_paper_there(x + 1, y) else 0  # right
        found += 1 if is_paper_there(x - 1, y) else 0  # left
        found += 1 if is_paper_there(x, y + 1) else 0  # down
        found += 1 if is_paper_there(x, y - 1) else 0  # up
        # check diagonal spots
        found += 1 if is_paper_there(x + 1, y - 1) else 0  # top right
        found += 1 if is_paper_there(x - 1, y - 1) else 0  # top left
        found += 1 if is_paper_there(x + 1, y + 1) else 0  # bottom right
        found += 1 if is_paper_there(x - 1, y + 1) else 0  # bottom left

        if found < 4:
            t += 1

print(t)
