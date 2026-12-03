lines = [list(map(int,x.split())) for x in open('input.txt').read().split("\n")]
import itertools
T = 0
for line in lines:
    is_good = True
    for i in itertools.permutations([0,1,2], r=3):
        if not (abs(line[i[0]] - line[i[1]])<line[i[2]]<abs(line[i[0]] + line[i[1]])):
            is_good = False
            break
    if is_good:
        T+=1
print(T)