lines = [[int(k), list(map(int, v.split()))]for k, v in (x.split(": ") for x in open('input.txt').read().split("\n"))]


# curr_vals LIST will hold the nums after the colon
# curr_i will INT be the index of the current recursion
# all_nums LIST will be the results of the previous operations
def do_all_operations(all_nums, curr_i, curr_vals):
    if curr_i == len(all_nums):
        return curr_vals
    temp_nums = []
    for num in curr_vals:
        temp_nums.append(num+all_nums[curr_i])
        temp_nums.append(num*all_nums[curr_i])
        temp_nums.append(int(str(num) + str(all_nums[curr_i])))
    return do_all_operations(all_nums, curr_i+1, temp_nums)


result = 0
for line in lines:
    # print(line[1])
    all_results = do_all_operations(line[1], 1, [line[1][0]])
    # print(all_results)
    if line[0] in all_results:
        result += line[0]

print(result)
# a = [81,40,27]
# b=1
# c = a[0]
# print(do_all_operations(a,b,c))
# # print(lines)
