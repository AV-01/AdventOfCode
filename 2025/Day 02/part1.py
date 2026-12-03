lines = [list(map(int,x.split('-'))) for x in open('input.txt').read().split(',')]

T = 0
for line in lines:
    for x in range(line[0], line[1]+1):
        new_x = str(x)
        if (l:=len(new_x)) % 2 == 1: continue
        l = int(l/2)
        if new_x[:l] == new_x[l:]: T+=x

print(T)