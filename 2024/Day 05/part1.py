with open('input.txt', 'r') as f:
    lines = f.read().split("\n")

rules = [list(map(int,x.split("|"))) for x in lines[:lines.index('')]]
pages = [list(map(int,x.split(","))) for x in lines[lines.index('')+1:]]

all_rules = {}

for i in rules:
    try:
        all_rules[str(i[0])].append(i[1])
    except:
        all_rules[str(i[0])] = [i[1]]

print(all_rules)

good_indices = []
index = 0
for p in pages:
    is_a_good_index = True
    for x in range(len(p)):
        try:
            get_rules = all_rules[str(p[x])]
        except:
            continue
        pages_before = p[:x]
        for z in pages_before:
            if z in get_rules:
                is_a_good_index = False
                break
    if is_a_good_index:
        good_indices.append(index)
    index+=1

print(good_indices)

sum = 0
for i in good_indices:
    sum += pages[i][int(len(pages[i])/2)]

print(sum)