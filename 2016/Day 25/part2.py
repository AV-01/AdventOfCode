lines = [int(x) for x in open('input.txt').read().split('\n')]
target_val = int(sum(lines)/4)
import itertools
# import math
for i in range(1, len(lines)):
    qes_val = []
    for combo in itertools.combinations(lines, i):
        if sum(combo) == target_val:
            qe_val = 1
            for j in combo:
                qe_val *= j
            qes_val.append(qe_val)
    if qes_val:
        print(min(qes_val))
        break