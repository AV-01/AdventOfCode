lines = open("input.txt").read()
x, y = 0, 0
houses = {(0, 0)}
for char in lines:
    if char == ">":
        x += 1
        houses.add((x,y))
    elif char == "<":
        x -= 1
        houses.add((x,y))
    elif char == "^":
        y += 1
        houses.add((x,y))
    elif char == "v":
        y -= 1
        houses.add((x,y))
print(len(houses))