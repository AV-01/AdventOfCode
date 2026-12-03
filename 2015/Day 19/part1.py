lines = open('input.txt').read().split('\n')
dna = lines[-1]
instructions = {}
for i in lines[:lines.index('')]:
    key,val = i.split(" => ")[0],i.split(" => ")[1]
    if instructions.get(key) is None:
        instructions[key] = []
    instructions[key].append(val)
total_possible = 0
import re
new_combos = set()
for key, val in instructions.items():
    i = 0
    all_indices = [(match.start(),match.end()) for match in re.finditer(key, dna)]
    for v in val:
        for i in all_indices:
            new_combos.add(dna[:i[0]] + v + dna[i[1]:])

print(len(new_combos))