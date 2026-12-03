curr = list(map(int, open('input.txt').read().strip().split()))
N = len(curr)
visited = [curr.copy()]
multi = []
CYCLES = 0
while 1:
    max_ind = -1
    max_val = -1
    for ind, val in enumerate(curr):
        if val > max_val:
            max_ind = ind
            max_val = val

    curr[max_ind] = 0
    ind = max_ind+1
    while max_val > 0:
        curr[ind%N] += 1
        ind += 1
        max_val -= 1
    if curr in visited:

        # print(CYCLES+1)
        multi = curr
        break
    else:
        CYCLES += 1
        visited.append(curr.copy())
        

found = []
for ind, val in enumerate(visited):
    if val == multi:
        print(len(visited) - ind)
        break

# print(found)
# print(found[1][0] - found[0][0])