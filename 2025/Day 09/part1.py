lines = [list(map(int, x.split(','))) for x in open('input.txt').read().split("\n")]

max_area = 0
for a in range(len(lines)):
    for b in range(a+1, len(lines)):
        p1 = lines[a]
        p2=lines[b]
        area = abs((abs(p1[0]-p2[0])+1) * abs((p1[1]-p2[1])+1))
        if area > max_area:
            max_area = area

print(max_area)