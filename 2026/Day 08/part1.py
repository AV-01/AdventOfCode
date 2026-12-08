lines = open("input.txt").read().strip().splitlines()

seed = lines[0].split()[1]
start = int(lines[1].split()[2])
length = int(lines[2].split()[2])

curr_size = 1
i = 0
while len(seed) < start + length:
    temp = seed[i:i+curr_size][::-1]
    # print(temp)
    seed += temp

    curr_size += 1
    i += 1

print(seed[start-1:start + length-1])

# print(seed)
# print(lines)