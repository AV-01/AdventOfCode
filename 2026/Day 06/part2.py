lines = open("input.txt").read().strip().split()
from collections import defaultdict

connections = defaultdict(list)
for line in lines:
    a, b = line.split('-')
    for letter in b.split(','):
        connections[a].append(letter)
        connections[letter].append(a)

print(len(connections))
degrees = defaultdict(int)
for light in connections:
    degrees[len(connections[light])] += 1
print(degrees)

side = 41
corners = [light for light in connections if len(connections[light]) == 2]
print(corners)

def distances(start):
    dist = defaultdict(int)
    dist[start] = 0
    queue = [start]
    while queue:
        here = queue.pop(0)
        for there in connections[here]:
            if there not in dist:
                dist[there] = dist[here] + 1
                queue.append(there)
    return dist

for c in corners:
    d = distances(c)
    row = []
    for other in corners:
        row.append(d[other])
    print(c, row)

a = corners[0]
from_a = distances(a)
b = [light for light in corners if from_a[light] == side - 1][0]
from_b = distances(b)
print(a, b)

pos = {}
for light in connections:
    x = (from_a[light] + from_b[light] - (side - 1)) // 2
    y = (from_a[light] - from_b[light] + (side - 1)) // 2
    pos[light] = (x, y)

print(pos["1"], pos["2"], pos["3"], pos["2026"])

known = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

for swap in (False, True):
    for sx in (1, -1):
        for sy in (1, -1):
            moved = {}
            for light in connections:
                x, y = pos[light]
                if swap:
                    x, y = y, x
                moved[light] = (sx * x, sy * y)
            off1 = (known["1"][0] - moved["1"][0], known["1"][1] - moved["1"][1])
            off2 = (known["2"][0] - moved["2"][0], known["2"][1] - moved["2"][1])
            off3 = (known["3"][0] - moved["3"][0], known["3"][1] - moved["3"][1])
            if off1 == off2 == off3:
                print((moved["2026"][0] + off1[0], moved["2026"][1] + off1[1]))

# print(pos)
# print(connections)
