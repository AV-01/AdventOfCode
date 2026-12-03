lines = [int(x) for x in open('input.txt').read().split('\n')]
import itertools
target = 150
T = [0]*len(lines)
for r in range(len(lines)+1):
    for c in itertools.combinations(lines,r):
        if sum(c) == target:
            T[r] += 1
for i in T:
    if i > 0:
        print(i)
        break
# print(T)