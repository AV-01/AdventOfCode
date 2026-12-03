import sys,os

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")

import itertools
words = sys.stdin.read().split()
words[-1] = words[-1].replace("#", "")
column_width = 30
lines = []
temp = []
curr_len = 0
for i in words:
    if curr_len + len(i) < column_width:
        curr_len += len(i)+1
        temp.append(i)
    else:
        curr_len = 0
        lines.append(temp)
        temp = [i]
        curr_len = len(i)

for line in lines:
    line_len = sum([len(x) for x in line])
    print(line)
    print(line_len)