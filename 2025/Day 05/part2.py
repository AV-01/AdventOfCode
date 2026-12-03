lines = open('input.txt').read().split("\n")
ranges = [list(map(int, x.split('-'))) for x in lines[:lines.index("")]]
ranges.sort()
i = 0
while i < len(ranges) - 1:
    line1 = ranges[i]
    line2 = ranges[i + 1]
    if line1[1] < line2[0]:
        i += 1
        continue
    ranges[i] = [min(line1[0], line2[0]), max(line1[1], line2[1])]
    ranges.pop(i + 1)
t = 0
for r in ranges:
    t += r[1] - r[0] + 1

print(t)
