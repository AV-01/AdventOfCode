program = open('input.txt').read().strip().splitlines()[0]
pattern = "roygbv"

dist = 0
i = 0
prev_index = 0
for index in range(len(program)):
    curr = program[index]
    if index == 0 and program[0] == "r":
        dist += 1
        i += 1
    if index != 0 and program[index] == program[index - 1]:
        dist += 1
        i += 1
    while curr != pattern[i % len(pattern)]:
        print(curr, i, dist)
        dist += 1
        i += 1
    prev_index = i

    print(curr, i, dist)

print(dist)