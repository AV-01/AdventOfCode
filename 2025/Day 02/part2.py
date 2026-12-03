lines = [list(map(int, x.split('-'))) for x in open('input.txt').read().split(',')]

from math import sqrt

from functools import cache

# this code takes a long time!! memoization has no effect, i just put it in to make me feel better
@cache
def get_divisors(x):
    r = set()
    for i in range(1, int(sqrt(x)) + 1):
        if x % i == 0:
            r.add(i)
            r.add(x // i)
    r.remove(x)
    return r


@cache
def split_spring(int_x):
    str_x = str(int_x)
    l_x = len(str_x)
    all_possible_splits = get_divisors(l_x)
    # if l_x % 2 == 0 and str_x[:int(l_x / 2)] == str_x[int(l_x / 2):]: return True
    for x in all_possible_splits:
        temp = set()
        for i in range(l_x // x):
            temp.add(str_x[x * i:x * i + x])
        if len(temp) == 1:
            return True
    return False


T = 0
for line in lines:
    for x in range(line[0], line[1] + 1):
        if split_spring(x):
            T += x
print(T)
