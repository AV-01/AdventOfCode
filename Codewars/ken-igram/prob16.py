lines = [x.split() for x in open('input.txt','r').read().splitlines()]
grid_size = int(lines[0][0])

def get_row_col(cell_index):
    r = (int(cell)-1)//grid_size
    c = (int(cell)-1) % grid_size
    return (r,c)

cages = []
for cage in lines[1:]:
    # convert cells int (r,c) format
    temp = {'target':int(cage[0]), 'op':cage[1]}
    temp_cells = []
    for cell in cage[3:]:
        temp_cells.append(get_row_col(cell))
    temp['cells'] = temp_cells
    cages.append(temp)

grid = [[0 for _ in range(grid_size)] for _ in range(grid_size)]

def is_safe_row_col(r,c,num):
    if num in grid[r]: return False
    for i in range(grid_size):
        if grid[i][c] == num: return False
    return True

def cage_is_full(r,c):
    for cage in cages:
        if (r,c) in cage['cells']:
            for (r1,c1) in cage['cells']:
                if grid[r1][c1] == 0: return False
            return True

def check_cage_math(r,c):
    for cage in cages:
        if (r,c) in cage['cells']:

            if cage['op'] == "+":
                temp = 0
                for (r1,c1) in cage['cells']:
                    temp += grid[r1][c1]
                return temp
            # if cage['op'] == "-":
            #     temp = 0
            #     for (r1,c1) in cage['cells']:
            #         temp += grid[r1][c1]
            #     return temp
            return True