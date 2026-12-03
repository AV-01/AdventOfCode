import itertools
import math

lines = [(x.split(" = ")[0].split(' to '), int(x.split(" = ")[1])) for x in open('input.txt').read().split('\n')]


def get_distance(c1, c2):
    for c in lines:
        if c1 in c[0] and c2 in c[0]:
            return c[1]


cities = set()
for line in lines:
    cities.add(line[0][0])
    cities.add(line[0][1])

max_distance = -math.inf
for p in itertools.permutations(cities):
    d = 0
    for i in range(len(p) - 1):
        d += get_distance(p[i], p[i + 1])
    if d > max_distance:
        max_distance = d
print(max_distance)
