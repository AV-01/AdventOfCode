lines = open('input.txt').read().strip().splitlines()

lines = [[x for x in y] for y in lines]

rows = len(lines)
cols = len(lines[0])

def get_value(row, col):
    if 0 <= row < rows and 0 <= col < cols:
        return lines[row][col]
    return '.'

ans = 0
for row in range(rows):
    for col in range(cols):
        if get_value(row, col) == '.':
            continue
        for i in range(1, rows - row):
            if get_value(row, col) == "#" and get_value(row + i, col) == "#" and get_value(row + i, col + i) == "#" and get_value(row, col+i) == "#":
                ans += 1

print(lines)
print(ans)