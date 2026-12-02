program = open('input.txt').read().strip().splitlines()[0]
pattern = "roygbv"

from collections import Counter

counts = Counter(program)

from itertools import permutations




def get_dist(program):
    dist = 0
    i = 0
    prev_index = 0
    for index in range(len(program)):
        curr = program[index]
        if index == 0 and program[0] == "r":
            dist += 1
            i += 1
        if index != 0 and program[index] == program[index - 1]:
            dist += 1
            i += 1
        while curr != pattern[i % len(pattern)]:
            # print(curr, i, dist)
            dist += 1
            i += 1
        prev_index = i

        # print(curr, i, dist)

    return dist



print(get_dist(program))

print(counts.keys())
best = 0
for perm in permutations(counts.keys()):
    print(perm)
    new_program = ""
    for p in perm:
        new_program += p * counts[p]
    curr_dist = get_dist(new_program)
    print(p, curr_dist)
    best = max(best, curr_dist)

print(best)