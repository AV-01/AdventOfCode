lines = open("input.txt").read().strip().splitlines()

seed = lines[0].split()[1]
start = int(lines[1].split()[2]) + 100000000000000
length = int(lines[2].split()[2])

curr_size = 1
i = 0

from math import sqrt, ceil
times_to_run_loop = ceil (( - 1 + sqrt(1 + 4 * 2 * (start - len(seed))) )/ 2)
print(times_to_run_loop)

# for _ in range(times_to_run_loop):
#     temp = seed[i:i+curr_size][::-1]
#     # print(temp)
#     seed += temp

#     curr_size += 1
#     i += 1

nums = []
ans = ""

true_ans = "dceacbed"
for i in range(start, start + length):
    # print(i, true_ans[i - start])
    while i > len(seed):
        n = ceil (( - 1 + sqrt(1 + 4 * 2 * (i - len(seed))) )/ 2)
        before = len(seed) + n * (n-1) / 2
        k = i - before
        i = 2*n - k
        print(i)

    # print(p)
    nums.append(i)
    ans += seed[int(i) - 1]
    # print()
    # print(seed[int(p) - 1], end="")
# print(seed.index("dceacbed"))
# print(seed[start-1:start + length-1])
# print()

print(nums)
print(ans)
# print(seed)
# print(lines)

