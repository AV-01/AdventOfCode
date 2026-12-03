def handle_line(line):
    if line[0:7] == "turn on":
        command = "on"
        x1, y1 = list(map(int, line.split()[2].split(",")))
        x2, y2 = list(map(int, line.split()[4].split(",")))
        return command, x1, y1, x2, y2
    elif line[0:8] == "turn off":
        command = "off"
        x1, y1 = list(map(int, line.split()[2].split(",")))
        x2, y2 = list(map(int, line.split()[4].split(",")))
        return command, x1, y1, x2, y2
    command = "toggle"
    x1, y1 = list(map(int, line.split()[1].split(",")))
    x2, y2 = list(map(int, line.split()[3].split(",")))
    return command, x1, y1, x2, y2


lines =[handle_line(x) for x in open('input.txt').read().split("\n")]
print(lines)
lights = []
for i in range(1000):
    temp = []
    for j in range(1000):
        temp.append(False)
    lights.append(temp)

for line in lines:
    if line[0] == "on":
        for y in range(min(line[2], line[4]), max(line[2], line[4])+1):
            for x in range(min(line[1], line[3]), max(line[1], line[3])+1):
                lights[y][x] = True
    if line[0] == "off":
        for y in range(min(line[2], line[4]), max(line[2], line[4])+1):
            for x in range(min(line[1], line[3]), max(line[1], line[3])+1):
                lights[y][x] = False
    if line[0] == "toggle":
        for y in range(min(line[2], line[4]), max(line[2], line[4])+1):
            for x in range(min(line[1], line[3]), max(line[1], line[3])+1):
                lights[y][x] = not lights[y][x]

t = 0
for i in lights:
    for j in i:
        if j:
            t += 1
print(t)