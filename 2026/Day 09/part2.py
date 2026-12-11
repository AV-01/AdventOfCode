lines = open("input.txt").read().strip().splitlines()


grid = [[x for x in y] for y in lines]

R = len(grid)
C = len(grid[0])

def get_pos(row, col):
    if 0 <= row < R and 0 <= col < C:
        return grid[row][col]
    return '#'


d = [(1,0), (-1,0), (0, 1), (0,-1)]

print()
for row in grid:
    print("".join(row))


def improve():
    for row in range(R):
        for col in range(C):
            if get_pos(row, col) != ".":
                continue
            valid_neighbors = []
            if get_pos(row+1, col) in ['.', 'J', '|', 'L']:
                valid_neighbors.append((1, 0))
            if get_pos(row-1, col) in ['.', 'F', '|', '7']:
                valid_neighbors.append((-1, 0))
            if get_pos(row, col+1) in ['.', '7', '-', 'J']:
                valid_neighbors.append((0, 1))
            if get_pos(row, col-1) in ['.', 'F', '-', 'L']:
                valid_neighbors.append((0, -1))
            if len(valid_neighbors) == 2:
                if (1, 0) in valid_neighbors and (-1, 0) in valid_neighbors:
                    grid[row][col] = '|'
                if (0, -1) in valid_neighbors and (0, 1) in valid_neighbors:
                    grid[row][col] = '-'
                if (1, 0) in valid_neighbors and (0, 1) in valid_neighbors:
                    grid[row][col] = 'F'
                if (1, 0) in valid_neighbors and (0, -1) in valid_neighbors:
                    grid[row][col] = '7'
                if (-1, 0) in valid_neighbors and (0, 1) in valid_neighbors:
                    grid[row][col] = 'L'
                if (-1, 0) in valid_neighbors and (0, -1) in valid_neighbors:
                    grid[row][col] = 'J'

def refine():
    for row in range(R):
        for col in range(C):
            if get_pos(row, col) != ".":
                continue
            valid_neighbors = []
            if get_pos(row+1, col) in ['J', '|', 'L']:
                valid_neighbors.append((1, 0))
            if get_pos(row-1, col) in ['F', '|', '7']:
                valid_neighbors.append((-1, 0))
            if get_pos(row, col+1) in ['7', '-', 'J']:
                valid_neighbors.append((0, 1))
            if get_pos(row, col-1) in ['F', '-', 'L']:
                valid_neighbors.append((0, -1))
            if len(valid_neighbors) == 2:
                if (1, 0) in valid_neighbors and (-1, 0) in valid_neighbors:
                    grid[row][col] = '|'
                if (0, -1) in valid_neighbors and (0, 1) in valid_neighbors:
                    grid[row][col] = '-'
                if (1, 0) in valid_neighbors and (0, 1) in valid_neighbors:
                    grid[row][col] = 'F'
                if (1, 0) in valid_neighbors and (0, -1) in valid_neighbors:
                    grid[row][col] = '7'
                if (-1, 0) in valid_neighbors and (0, 1) in valid_neighbors:
                    grid[row][col] = 'L'
                if (-1, 0) in valid_neighbors and (0, -1) in valid_neighbors:
                    grid[row][col] = 'J'

before = [x.copy() for x in grid]
improve()
refine()
while before != grid:
    before = [x.copy() for x in grid]
    refine()
    improve()

# for _ in range(2000):
#     refine()
#     improve()

# # 
print()
for row in grid:
    print("".join(row))


ans = 0
score = {"|" : 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
for row in range(R):
    for col in range(C):
        if get_pos(row, col) in score:
            ans += (1 + row + 1000 * col) * score[get_pos(row, col)]

print(ans)
# 8086139415