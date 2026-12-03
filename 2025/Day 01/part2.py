lines = [(1 if x[0]=='R' else -1, int(x[1:])) for x in open('input.txt').read().split('\n')]
x = 50
t = 0
for i in lines:
    direction, distance = i
    for _ in range(distance):
        x+=direction
        if x == 100:
             x=0
        if x == -1:
            x = 99
        if x == 0:
            t += 1

print(t)