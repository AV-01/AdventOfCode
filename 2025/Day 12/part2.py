lines = [x.split() for x in open('input.txt').read().split("\n")]

data = {}
for line in lines:
    data[line[0].replace(":","")] = [x for x in line[1:]]
from functools import cache

@cache
def count(start, end):
    if start == end:
        return 1
    if start not in data:
        return 0
    total = 0
    for node in data[start]:
        total += count(node, end)
    return total

svr_fft = count("svr", "fft")
svr_dac = count("svr", "dac")
dac_fft = count("dac", "fft")
fft_dac = count("fft", "dac")
dac_out = count("dac", "out")
fft_out = count("fft", "out")
path1 = svr_fft * fft_dac * dac_out
path2 = svr_dac * dac_fft * fft_out
print(path1+path2)
# print(len(all_paths))
# for path in all_paths:
#     if "fft" in path and "dac" in path:
#         T += 1
# print(all_paths)