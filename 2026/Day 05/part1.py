lines = open("input.txt").read().strip().split()
lines = [x.replace("[", "").replace("]", "") for x in lines]

from itertools import product
from string import templatelib


seen = set()
for combo in product(lines, repeat=3):
    x = "0"
    try:
        for i in combo:
            if len(i) == 1:
                if x == "0":
                    x = i
                else: 
                    x += i
            elif i[0] == "*":
                x = str(int(x) * int(i[1:]))
            elif i[0] == "/":
                x = str(int(x) // int(i[1:]))
            elif "->" in i:
                a, b = i.split("->")
                x = x.replace(a, b)
            elif i == "bksp":
                x = x[: len(x) - 1]
                if x == "":
                    x = "0"
            elif i == "oct":
                temp = oct(int(x)).replace("0o", "")
                x = temp
        seen.add(x)
    except Exception as e:
        print(e)
        continue
    # a += 1
    print(combo, x)

print(seen)
a = 0
for i in seen:
    try:
        a += int(i)
    except:
        continue
print(lines)
print(a)
