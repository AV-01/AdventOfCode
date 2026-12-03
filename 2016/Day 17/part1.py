lines = [int(x) for x in open('input.txt').read().split('\n')]
import itertools
target = 150
T = 0
for r in range(len(lines)+1):
    for c in itertools.combinations(lines,r):
        if sum(c) == target:
            T += 1
print(T)