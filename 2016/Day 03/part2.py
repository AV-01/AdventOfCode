lines = [list(map(int,x.split())) for x in open('input.txt').read().split("\n")]
triangles = []
for i in range(0,len(lines),3):
    t1 = []
    t2 = []
    t3 = []
    t1.append(lines[i][0])
    t1.append(lines[i+1][0])
    t1.append(lines[i+2][0])

    t2.append(lines[i][1])
    t2.append(lines[i+1][1])
    t2.append(lines[i+2][1])

    t3.append(lines[i][2])
    t3.append(lines[i+1][2])
    t3.append(lines[i+2][2])

    triangles.append(t1)
    triangles.append(t2)
    triangles.append(t3)

import itertools
T = 0
for line in triangles:
    is_good = True
    for i in itertools.permutations([0,1,2], r=3):
        if not (abs(line[i[0]] - line[i[1]])<line[i[2]]<abs(line[i[0]] + line[i[1]])):
            is_good = False
            break
    if is_good:
        T+=1
print(T)