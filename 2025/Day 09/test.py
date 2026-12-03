p = [list(map(int, x.split(','))) for x in open('input.txt').read().split("\n")]
n = len(p)

def calc(p1, p2):
    x1, x2 = min(p1[0], p2[0]), max(p1[0], p2[0])
    y1, y2 = min(p1[1], p2[1]), max(p1[1], p2[1])
    return (x2-x1+1) * (y2-y1+1)

print(max(calc(p[i], p[j]) for i in range(n) for j in range(i+1, n)))

xset = {-1, 1_000_000} # make a coordinate that's extreme min and max
yset = {-1, 1_000_000}
for pp in p:
    xset.add(pp[0])
    yset.add(pp[1])

def compress(s):
    l, d = [], {}
    for value in sorted(s):
        d[value] = len(l)
        l.append(value)
    return l, d

px, xx = compress(xset)
py, yy = compress(yset)
R, C = len(py), len(px)

grid = [['.'] * C for _ in range(R)]
p.append(p[0])

for i, pp in enumerate(p):
    x, y = pp
    p[i] = xx[x], yy[y]