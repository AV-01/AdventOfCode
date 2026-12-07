lines = open("input.txt").read().strip().splitlines()

coords = {}
from collections import defaultdict
fail_counter = defaultdict(int)

while len(lines) > 0:
    to_drop = []
    for i, line in enumerate(lines):
        print(i, line)
        if "is at" in line:
            letter, coord = line.split(" is at ")
            coords[letter] = tuple(map(int, coord.split(',')))
            to_drop.append(i)
        elif "is" in line and "from" in line:
            temp = line.split(" ")
            letter = temp[0]
            diff = temp[2]
            ref = temp[4]
            print(letter, diff, ref)
            if ref in coords:
                dx, dy = map(int, diff.split(','))
                print(dx, dy)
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
                coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
                to_drop.append(i)
            else:
                fail_counter[line] += 1
                if fail_counter[line] >= 100:
                    to_drop.append(i)
        else:
            print("WHAT IS THIS")
            print(line)
    to_drop.sort(reverse=True)
    for d in to_drop:
        lines.pop(d)
print(lines)
print(coords)
print(coords["X"])