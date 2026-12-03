lines = open('input.txt').read().split("\n")
t = 0

for line in lines:
    pairs = []
    has_proper_pair = False  # determine if there is a "double" that appears multiple times(no overlaps!)
    for i in range(len(line) - 1):
        curr_pair = str(line[i] + line[i + 1])
        str_without_pair = line.replace(curr_pair, "")
        if len(str_without_pair) + 2 < len(line):
            has_proper_pair = True
    has_double = False  # determines if there is a double character separated by a space
    for i in range(1, len(line) - 1):
        if line[i - 1] == line[i + 1]:
            has_double = True
    if has_double and has_proper_pair:
        t += 1

print(t)
