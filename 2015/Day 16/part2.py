# pre data loading
given_conditions = """
children: 3
cats: 7
samoyeds: 2
pomeranians: 3
akitas: 0
vizslas: 0
goldfish: 5
trees: 3
cars: 2
perfumes: 1
"""
real_sue = {x.split(": ")[0] : int(x.split(": ")[1]) for x in given_conditions.strip().split('\n')}

lines = open('input.txt').read().split('\n')
sues = []
for line in lines:
    sue_prop = {x.split(": ")[0]: int(x.split(": ")[1]) for x in line[line.index(": ")+2:].split(", ")}
    sues.append(sue_prop)

for sue_num, sue in enumerate(sues):
    is_real_sue = True
    for prop_name, prop_val in sue.items():
        if prop_name in ['cats', 'trees']:
            if real_sue.get(prop_name) < prop_val:
                continue
            else:
                is_real_sue = False
                continue
        if prop_name in ['pomeranians', 'goldfish']:
            if real_sue.get(prop_name) > prop_val:
                continue
            else:
                is_real_sue = False
                continue
        if real_sue.get(prop_name,None) != prop_val:
            is_real_sue = False
    if is_real_sue:
        print(sue_num + 1)