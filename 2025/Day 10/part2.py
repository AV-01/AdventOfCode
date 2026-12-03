lines = [x.split() for x in open('input.txt').read().split("\n")]
d = []
print(lines)
for line in lines:
    temp = [line[0].replace('[', '').replace(']', '')]
    t = []
    for i in range(1, len(line) - 1):
        t.append(list(map(int, line[i].replace('(', '').replace(')', '').split(','))))
    temp.append(t)
    temp.append(list(map(int, line[-1].replace('{', '').replace('}', '').split(','))))
    d.append(temp)

from z3 import Int

# def solve(buttons, expected):
#     x = z3.Int([str(z) for z in range(len(buttons))])
#     opt = z3.Solver()
print('hi')
