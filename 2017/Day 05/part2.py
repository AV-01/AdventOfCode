lines = list(map(int, open('input.txt').read().strip().split("\n")))

index = 0
steps = 0

while index < len(lines):
    curr_index = index
    index += lines[curr_index]
    if lines[curr_index] >= 3:
        lines[curr_index] -= 1
    else:
        lines[curr_index] += 1
    steps += 1

print(steps)