lines = open("input.txt").read().strip().splitlines()

coords = {}
from collections import defaultdict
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
                coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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
# print(lines)
# print(coords)
print(len(coords))

# backwards

lines = open("input.txt").read().strip().splitlines()
fail_counter = defaultdict(int)

#backward
while len(lines) > 0:
    to_drop = []
    for i, line in enumerate(lines):
        # print(i, line)
        if "is at" in line:
            to_drop.append(i)
        elif "is" in line and "from" in line:
            temp = line.split(" ")
            # swapped letter and ref
            letter = temp[4]
            diff = temp[2]
            ref = temp[0]
            # print(letter, diff, ref)
            if ref in coords:
                dx, dy = map(int, diff.split(','))
                dx *= -1
                dy *= -1
                # reversed directions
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
                    coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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

# forward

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
                coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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

print(len(coords))


# backwards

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
            # swapped letter and ref
            letter = temp[4]
            diff = temp[2]
            ref = temp[0]
            # print(letter, diff, ref)
            if ref in coords:
                dx, dy = map(int, diff.split(','))
                dx *= -1
                dy *= -1
                # reversed directions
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
                    coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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

# forward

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
                coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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

print(len(coords))


#backward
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
            # swapped letter and ref
            letter = temp[4]
            diff = temp[2]
            ref = temp[0]
            # print(letter, diff, ref)
            if ref in coords:
                dx, dy = map(int, diff.split(','))
                dx *= -1
                dy *= -1
                # reversed directions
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
                    coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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



# forward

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
                coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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

print(len(coords))

def forward():
    # forward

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
                    coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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

print(len(coords))


def backward():
    #backward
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
                # swapped letter and ref
                letter = temp[4]
                diff = temp[2]
                ref = temp[0]
                # print(letter, diff, ref)
                if ref in coords:
                    dx, dy = map(int, diff.split(','))
                    dx *= -1
                    dy *= -1
                    # reversed directions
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
                        coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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

# improvements are already made by now, should've used funcs earlier /shrug
for _ in range(2):
    forward()
    backward()

hints = {}


# print(coords['X'])

seen = set()
lines = open("input.txt").read().strip().splitlines()

for i, line in enumerate(lines):
    if "is at" in line:
        letter, coord = line.split(" is at ")
        coords[letter] = tuple(map(int, coord.split(',')))
        to_drop.append(i)
        seen.add(letter) 
    elif "is" in line and "from" in line:
        temp = line.split(" ")
        # swapped letter and ref
        letter = temp[4]
        diff = temp[2]
        ref = temp[0]
        seen.add(letter)
        seen.add(ref)
        # print(letter, diff, ref)
        if ref in coords:
            dx, dy = map(int, diff.split(','))
            dx *= -1
            dy *= -1
            # reversed directions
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
        seen.add(letter)
        seen.add(ref1)
        seen.add(ref2)
        try:
            if letter not in coords:
                x1, y1 = coords[ref1]
                x2, y2 = coords[ref2]
                coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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

print("total coords", len(seen))


# hint system
lines = open("input.txt").read().strip().splitlines()
hint = {}
for i, line in enumerate(lines):
    if "is at" in line:
        letter, coord = line.split(" is at ")
        coords[letter] = tuple(map(int, coord.split(',')))
        to_drop.append(i)
        seen.add(letter) 
    elif "is" in line and "from" in line:
        temp = line.split(" ")
        # swapped letter and ref
        letter = temp[4]
        diff = temp[2]
        ref = temp[0]
        seen.add(letter)
        seen.add(ref)
        # print(letter, diff, ref)
        if ref in coords:
            dx, dy = map(int, diff.split(','))
            dx *= -1
            dy *= -1
            # reversed directions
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
        seen.add(letter)
        seen.add(ref1)
        seen.add(ref2)
        try:
            if letter not in coords:
                x1, y1 = coords[ref1]
                x2, y2 = coords[ref2]
                coords[letter] = ((x1 + x2) // 2, (y1 + y2) // 2)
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
