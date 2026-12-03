lines = open('input.txt').read().split("\n")
ranges = [list(map(int, x.split('-'))) for x in lines[:lines.index("")]]
ids = list(map(int, lines[lines.index("") + 1:]))
t = 0
for id in ids:
    for range in ranges:
        if range[0] < id < range[1] + 1:
            t += 1
            break
print(t)
