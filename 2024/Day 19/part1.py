lines = open('input.txt').read().split('\n')
patterns = lines[0].split(', ')
towels = lines[2:]

# so fast, it doesn't even need memoization!!!
def has_pattern(towel):
    if towel == "":
        return True
    for p in patterns:
        if towel.startswith(p) and has_pattern(towel[len(p):]): return True
    return False


T = 0
for x in towels:
    if has_pattern(x):
        T += 1
print(T)
