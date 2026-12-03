lines = [[x for x in y] for y in open('input.txt').read().split("\n")]
freq = {}
for r in range(len(lines)):
    for c in range(len(lines[0])):
        if (x:=lines[r][c]) != ".":
            if x in freq.keys():
                freq[x].append((r,c))
            else:
                freq[x] = [(r,c)]
T = 0
import itertools
def in_range(r,c):
    return 0<=r<len(lines) and 0<=c<len(lines[0])

seen = set()
for freq_val, coords in freq.items():
    for combo in itertools.combinations(coords, r=2):
        r1,c1 = combo[0]
        r2,c2 = combo[1]
        dr,dc = r2-r1, c2-c1
        i = 0
        anti1 = (r1 - dr*i, c1 - dc*i)
        anti2 = (r2 + dr*i, c2 + dc*i)
        while in_range(*anti1):
            seen.add(anti1)
            i += 1
            anti1 = (r1 - dr*i, c1 - dc*i)
        i=0
        while in_range(*anti2):
            seen.add(anti2)
            i+=1
            anti2 = (r2 + dr*i, c2 + dc*i)
print(len(seen))