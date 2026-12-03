from itertools import combinations

lines = open('input.txt').read().splitlines()
T = 0
for line in lines:
    line = list(map(int, line.strip().split()))
    for combo in combinations(line, r=2):
        if combo[0] % combo[1] == 0 or combo[1] % combo[0] == 0:
            T += max(combo) // min(combo)
            break

print(T)