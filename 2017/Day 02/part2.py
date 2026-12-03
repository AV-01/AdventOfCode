keypad = [[0, 0, 1, 0, 0], [0, 2, 3, 4, 0], [5, 6, 7, 8, 9],
          [0, "A", "B", "C", 0], [0, 0, "D", 0, 0]]
x, y = 0, 2
lines = [[x for x in y] for y in open('input.txt').read().split('\n')]
ans = ""

def check_valid(new_x, new_y):
    if 0 <= new_x < 5 and 0 <= new_y < 5 and keypad[new_y][new_x] != 0:
        return True
    return False


for line in lines:
    for move in line:
        if move == 'U':
            if check_valid(x, y - 1):
                y -= 1
        elif move == 'D':
            if check_valid(x, y + 1):
                y += 1
            # y += 1
        elif move == 'L':
            if check_valid(x - 1, y):
                x -= 1
        elif move == 'R':
            if check_valid(x + 1, y):
                x += 1
    ans += str(keypad[y][x])
print(ans)
