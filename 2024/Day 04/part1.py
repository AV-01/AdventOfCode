lines = open('input.txt').read().split('\n')
w = len(lines[0])
h = len(lines)
num_xmas = 0

# find horizonal xmas
# first going forward and backwards

for line in lines:
    for i in range(0,w-3):
        # forward and backward check
        if line[i:i+4] in ["XMAS", "SAMX"]:
            num_xmas += 1

# find vertical xmas
for x in range(0, w):
    for y in range(0, h-3):
        first_letter = lines[y][x]
        second_letter = lines[y+1][x]
        third_letter = lines[y+2][x]
        fourth_letter = lines[y+3][x]
        full_word = first_letter+second_letter+third_letter+fourth_letter
        if full_word in ["XMAS", "SAMX"]:
            num_xmas +=1
# find diagonal xmas

# find vertical xmas going top left to bottom right!!
for x in range(0, w-3):
    for y in range(0, h-3):
        first_letter = lines[y][x]
        second_letter = lines[y+1][x+1]
        third_letter = lines[y+2][x+2]
        fourth_letter = lines[y+3][x+3]
        full_word = first_letter+second_letter+third_letter+fourth_letter
        if full_word in ["XMAS", "SAMX"]:
            num_xmas +=1

# find diagonal xmas going bottom left to top right!! bounds were tricky to find
for x in range(0, w-3):
    for y in range(h-1, 2, -1):
        first_letter = lines[y][x]
        second_letter = lines[y-1][x+1]
        third_letter = lines[y-2][x+2]
        fourth_letter = lines[y-3][x+3]
        full_word = first_letter+second_letter+third_letter+fourth_letter
        if full_word in ["XMAS", "SAMX"]:
            num_xmas +=1

print(num_xmas)