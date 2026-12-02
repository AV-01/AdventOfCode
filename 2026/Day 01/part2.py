from collections import Counter
ids = open("input.txt").read().splitlines()
counter = Counter(ids)


stuff = []
ans = 1
for key, value in counter.items():
    stuff.append((value, int(key)))

stuff.sort(reverse=False)
# print(stuff)
print(stuff[0][1] * stuff[1][1] * stuff[2][1])