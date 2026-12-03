import itertools
import math

a = [x.split() for x in open('input.txt').read().split("\n")]
data = [[sorted([b[0], b[10].replace(".", "")]), (-1 if b[2] == "lose" else +1) * int(b[3])] for b in a]
names = set(b[0] for b in a)


def calc_happy(n1, n2):
    r = 0
    for d in data:
        if n1 in d[0] and n2 in d[0]:
            r += d[1]
    return r


orders = list(itertools.permutations(names))
max_happiness = - math.inf
for o in orders:
    temp = 0
    for i in range(len(o)):
        temp += calc_happy(o[i - 1], o[i])
    if temp > max_happiness:
        max_happiness = temp

print(max_happiness)
