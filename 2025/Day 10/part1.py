lines = [x.split() for x in open('input.txt').read().split("\n")]
d = []
for line in lines:
    temp = [line[0].replace('[', '').replace(']', '')]
    t = []
    for i in range(1, len(line) - 1):
        t.append(list(map(int, line[i].replace('(', '').replace(')', '').split(','))))
    temp.append(t)
    temp.append(list(map(int, line[-1].replace('{', '').replace('}', '').split(','))))
    d.append(temp)

import itertools


def get_options(len_r):
    return list(itertools.product([0, 1], repeat=len_r))


def get_sol(expected):
    return [0 if e == '.' else 1 for e in expected]


# print(d)
RESULT = 0
for x in d:
    options = get_options(len(x[1]))
    expected = get_sol(x[0])
    min_button_presses = float('inf')
    for option in options:
        result = [0] * len(x[0])
        for i in range(len(x[1])):
            if option[i] == 1:
                for c in x[1][i]:
                    result[c] += 1
        result = [x % 2 for x in result]
        if result == expected:
            u = 0
            for m in option:
                if m == 1:
                    u += 1
            min_button_presses = min(u, min_button_presses)
    RESULT += min_button_presses
print(RESULT)
