lines = open('input.txt').read().split("\n")

def get_col_val(col):
    to_r =  ""
    for i in range(len(lines)-1):
        try:
            if (x:= lines[i][col])==" ":
                continue
            to_r += x
        except:
            continue
    return to_r

max_len = 0
for i in lines:
    if len(i) > max_len:
        max_len = len(i)
all_nums = [get_col_val(x) for x in range(max_len)]
print(all_nums)
grouped_all_nums = []
temp = []
for a in all_nums:
    if a != "":
        temp.append(a)
    else:
        grouped_all_nums.append(temp)
        temp  = []
grouped_all_nums.append(temp)
print(grouped_all_nums)
op_index = 0
mega_t = 0
for i in range(len(lines[-1])):
    if lines[-1][i] == "*":
        t=1
        for b in grouped_all_nums[op_index]:
            t*=int(b)
        mega_t += t
        op_index+=1
    if lines[-1][i] == "+":
        t=0
        for b in grouped_all_nums[op_index]:
            t+=int(b)
        mega_t += t
        op_index+=1
    else:
        continue

print(mega_t)
# nums = []
# temp_num = ""
# for i in range(len(lines)-1):
