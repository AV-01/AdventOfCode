a = [a.split() for a in open('input.txt').read().split('\n')]
data = [[b[0], int(b[3]), int(b[6]), int(b[13])] for b in a]
t = 2503
times = [0] * len(data)
for t_i in range(1, t + 1):
    temp_time = []
    for index, deer in enumerate(data):
        DISTANCE = 0
        cycle_time = deer[2] + deer[3]
        total_cycles = t_i // cycle_time
        leftover_time = t_i % cycle_time
        DISTANCE += total_cycles * (deer[1] * deer[2])
        if leftover_time <= deer[2]:
            DISTANCE += leftover_time * deer[1]
        else:
            DISTANCE += deer[2] * deer[1]
        temp_time.append(DISTANCE)
    max_time = max(temp_time)
    for i, d in enumerate(temp_time):
        if d == max_time:
            times[i] += 1

print(max(times))
