keypad = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
x, y = 1, 1
lines = [[x for x in y] for y in open('input.txt').read().split('\n')]
ans = ""
for line in lines:
    for move in line:
        if move == 'U':
            y -= 1
        elif move == 'D':
            y += 1
        elif move == 'L':
            x -= 1
        elif move == 'R':
            x += 1
        if x < 0:
            x = 0
        if y < 0:
            y = 0
        if y > 2:
            y = 2
        if x > 2:
            x = 2
    ans += str(keypad[y][x])
print(ans)
