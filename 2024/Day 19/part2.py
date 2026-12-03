lines = open('input.txt').read().split('\n')
patterns = lines[0].split(', ')
towels = lines[2:]
from functools import lru_cache
@lru_cache
def count_patterns(towel):
    if towel == "":
        return 1
    count = 0
    for p in patterns:
        if towel.startswith(p):
            count += count_patterns(towel[len(p):])
    return count

T = 0
for x in towels:
    T+=count_patterns(x)
print(T)