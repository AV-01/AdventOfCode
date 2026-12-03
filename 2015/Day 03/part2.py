lines = open("input.txt").read()
x1, y1 = 0, 0
x2, y2 = 0, 0
houses = {(0, 0)}
turn = 0
for char in lines:
    if turn % 2 == 0:
        if char == ">":
            x1 += 1
            houses.add((x1,y1))
        elif char == "<":
            x1 -= 1
            houses.add((x1,y1))
        elif char == "^":
            y1 += 1
            houses.add((x1,y1))
        elif char == "v":
            y1 -= 1
            houses.add((x1,y1))
    else:
        if char == ">":
            x2 += 1
            houses.add((x2,y2))
        elif char == "<":
            x2 -= 1
            houses.add((x2,y2))
        elif char == "^":
            y2 += 1
            houses.add((x2,y2))
        elif char == "v":
            y2 -= 1
            houses.add((x2,y2))
    turn += 1
print(len(houses))