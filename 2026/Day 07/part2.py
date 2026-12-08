lines = open("input.txt").read().strip().splitlines()

coords = {}
from collections import defaultdict

def forward():
    lines = open("input.txt").read().strip().splitlines()
    fail_counter = defaultdict(int)

    while len(lines) > 0:
        to_drop = []
        for i, line in enumerate(lines):
            # print(i, line)
            if "is at" in line:
                letter, coord = line.split(" is at ")
                coords[letter] = tuple(map(int, coord.split(',')))
                to_drop.append(i)
            elif "is" in line and "from" in line:
                temp = line.split(" ")
                letter = temp[0]
                diff = temp[2]
                ref = temp[4]
                # print(letter, diff, ref)
                if ref in coords:
                    dx, dy = map(int, diff.split(','))
                    # print(dx, dy)
                    x, y = coords[ref]
                    coords[letter] = (x + dx, y + dy)
                    to_drop.append(i)
                else:
                    fail_counter[line] += 1
                    if fail_counter[line] >= 100:
                        to_drop.append(i)
            elif " between " in line:
                temp = line.split()
                letter = temp[0]
                ref1 = temp[3]
                ref2 = temp[5]
                if ref1 in coords and ref2 in coords:
                    x1, y1 = coords[ref1]
                    x2, y2 = coords[ref2]
                    coords[letter] = ((x1 + x2) / 2, (y1 + y2) / 2)
                    to_drop.append(i)
                else:
                    fail_counter[line] += 1
                    if fail_counter[line] >= 100:
                        to_drop.append(i)
            else:
                # print("WHAT IS THIS")
                # print(line)
                continue
        to_drop.sort(reverse=True)
        for d in to_drop:
            lines.pop(d)

def backward():
    lines = open("input.txt").read().strip().splitlines()
    fail_counter = defaultdict(int)

    while len(lines) > 0:
        to_drop = []
        for i, line in enumerate(lines):
            # print(i, line)
            if "is at" in line:
                to_drop.append(i)
            elif "is" in line and "from" in line:
                temp = line.split(" ")
                letter = temp[4]
                diff = temp[2]
                ref = temp[0]
                # print(letter, diff, ref)
                if ref in coords:
                    dx, dy = map(int, diff.split(','))
                    dx *= -1
                    dy *= -1
                    # print(dx, dy)
                    x, y = coords[ref]
                    coords[letter] = (x + dx, y + dy)
                    to_drop.append(i)
                else:
                    fail_counter[line] += 1
                    if fail_counter[line] >= 100:
                        to_drop.append(i)
            elif " between " in line:
                temp = line.split()
                letter = temp[0]
                ref1 = temp[3]
                ref2 = temp[5]
                try:
                    if letter not in coords:
                        x1, y1 = coords[ref1]
                        x2, y2 = coords[ref2]
                        coords[letter] = ((x1 + x2) / 2, (y1 + y2) / 2)
                        to_drop.append(i)
                    elif ref1 not in coords:
                        x1, y1 = coords[letter]
                        x2, y2 = coords[ref2]
                        x = (2*x1 - x2)
                        y = (2*y1 - y2)
                        coords[ref1] = (x, y)
                        to_drop.append(i)
                    elif ref2 not in coords:
                        x1, y1 = coords[letter]
                        x2, y2 = coords[ref1]
                        x = (2*x1 - x2)
                        y = (2*y1 - y2)
                        coords[ref2] = (x, y)
                        to_drop.append(i)
                    else:
                        fail_counter[line] += 1
                        if fail_counter[line] >= 100:
                            to_drop.append(i)
                except:
                    fail_counter[line] += 1
                    if fail_counter[line] >= 100:
                        to_drop.append(i)
            else:
                # print("WHAT IS THIS")
                # print(line)
                continue
        to_drop.sort(reverse=True)
        for d in to_drop:
            lines.pop(d)
    print(len(coords))

def simil_solve():
    import numpy as np

    instructions = [line.split() for line in lines]
    points = {}
    for line, t in zip(lines, instructions):
        if "is at" in line:
            names = (t[0],)
        elif "is" in line and "from" in line:
            names = (t[0], t[4])
        elif " between " in line:
            names = (t[0], t[3], t[5])
        else:
            continue
        for name in names:
            if name not in coords and name not in points:
                points[name] = len(points)

    if not points:
        return

    matrix = np.zeros((len(instructions), len(points)))
    target = np.zeros((len(instructions), 2))

    def add(row, name, coefficient):
        if name in coords:
            x, y = coords[name]
            target[row, 0] -= coefficient * x
            target[row, 1] -= coefficient * y
        else:
            matrix[row, points[name]] += coefficient

    for row, (line, t) in enumerate(zip(lines, instructions)):
        if "is at" in line:
            target[row] = tuple(map(int, t[3].split(",")))
            add(row, t[0], 1)
        elif "is" in line and "from" in line:
            target[row] = tuple(map(int, t[2].split(",")))
            add(row, t[0], 1)
            add(row, t[4], -1)
        elif " between " in line:
            add(row, t[0], 2)
            add(row, t[3], -1)
            add(row, t[5], -1)
        else:
            continue

    # print(matrix.shape, target.shape)
    u, singular, vt = np.linalg.svd(
        matrix, full_matrices=matrix.shape[0] < matrix.shape[1]
    )
    tolerance = np.finfo(float).eps * max(matrix.shape) * singular[0]
    rank = np.count_nonzero(singular > tolerance)
    # print(rank, len(points))
    positions = vt[:rank].T @ (
        (u[:, :rank].T @ target) / singular[:rank, None]
    )
    if not np.allclose(matrix @ positions, target, rtol=1e-9, atol=1e-7):
        raise ValueError("Coordinate instructions are inconsistent")

    # print(positions)
    fixed = np.linalg.norm(vt[rank:], axis=0) < 1e-9
    for name, column in points.items():
        if fixed[column]:
            x, y = positions[column]
            # print(name, x, y)
            coords[name] = (round(2 * x) / 2, round(2 * y) / 2)


forward()
backward()
simil_solve()
print(len(coords))

print(coords["X"])