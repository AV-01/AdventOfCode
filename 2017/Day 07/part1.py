lines = open('input.txt').read().splitlines()
lines = [x.split() for x in lines]
all_towers = [x[0] for x in lines]
# print(all_towers)
for stack in lines:
    if len(stack) > 2:
        for i in range(3, len(stack)):
            # print(stack[i].replace(',',''))
            all_towers.remove(stack[i].replace(',',''))
        # for i in range()

print(all_towers[0])