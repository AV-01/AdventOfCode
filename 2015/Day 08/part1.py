lines = open('input.txt').read().split("\n")

str_literal = 0
str_val = 0
for line in lines:
    for c in line:
        str_literal += 1
    str_val += len(eval(line))

print(str_literal - str_val)
