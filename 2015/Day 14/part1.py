a = [a.split() for a in open('input.txt').read().split('\n')]
data = [[b[0], int(b[3]), int(b[6]), int(b[13])] for b in a]
t = 2503
times = []
for deer in data:
    DISTANCE = 0
    cycle_time = deer[2] + deer[3]
    total_cycles = t // cycle_time
    leftover_time = t % cycle_time
    DISTANCE += total_cycles * (deer[1] * deer[2])
    if leftover_time <= deer[2]:
        DISTANCE += leftover_time * deer[1]
    else:
        DISTANCE += deer[2] * deer[1]
    times.append(DISTANCE)
print(max(times))
