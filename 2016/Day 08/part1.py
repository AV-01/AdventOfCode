lines = open('input.txt').read().splitlines()

W = 50
H = 6

grid = [['.' for _ in range(W)] for _ in range(H)]

for line in lines:
    line = line.split()
    if line[0] == 'rect':
        w, h = map(int, line[1].split('x'))
        for row in range(h):
            for col in range(w):
                grid[row][col] = '#'

    elif line[1] == 'column':
        row_vals = []
        curr_col = int(line[2].split('=')[1])
        shift =int(line[4])
        for row in range(H):
            if grid[row][curr_col] == '#':
                row_vals.append(row)

        for i in range(len(row_vals)):
            row_vals[i] = (row_vals[i] + shift) % H

        for i in range(H):
            if i in row_vals:
                grid[i][curr_col] = '#'
            else:
                grid[i][curr_col] = '.'

    elif line[1] == 'row':
        col_vals = []
        curr_row = int(line[2].split('=')[1])
        shift = int(line[4])
        for col in range(W):
            if grid[curr_row][col] == "#":
                col_vals.append(col)

        for i in range(len(col_vals)):
            col_vals[i] = (col_vals[i] + shift) % W

        for i in range(W):
            if i in col_vals:
                grid[curr_row][i] = '#'
            else:
                grid[curr_row][i] = '.'
T = 0
for row in grid:
    for letter in row:
        if letter == '#':
            T += 1
    print(''.join(row))

print(T)