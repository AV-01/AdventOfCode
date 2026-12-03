lines = open('input.txt').read().split("\n")

str_literal = 0
new_str_val = 0
new_lines = []
for line in lines:
    new_str_val += 2
    for c in line:
        if c == "\"":
            new_str_val += 2
        elif c == "\\":
            new_str_val += 2
        else:
            new_str_val += 1
        str_literal += 1

print(new_str_val - str_literal)
