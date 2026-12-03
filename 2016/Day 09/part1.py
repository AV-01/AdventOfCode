lines = open('input.txt').read().strip().splitlines()

for line in lines:
    L = 0
    for i in range(len(line)):
        letter = line[i]
        if letter == '(':
            end_pos = line[i:].index(')')
            num_chars, repeat = 