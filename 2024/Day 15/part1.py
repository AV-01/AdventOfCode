def parse_input(filename):
    with open(filename, 'r') as f:
        lines = [line.rstrip('\n') for line in f if line.strip()]

    # Map parsing
    warehouse = []
    moves = ''
    for line in lines:
        if set(line) <= set('#.@O.'):
            warehouse.append(list(line))
        else:
            moves += line.strip()

    return warehouse, moves


def find_robot(warehouse):
    for y, row in enumerate(warehouse):
        for x, cell in enumerate(row):
            if cell == '@':
                return x, y
    return None, None


def move_robot(warehouse, moves):
    # Direction vectors
    dx = {'<': -1, '>': 1, '^': 0, 'v': 0}
    dy = {'<': 0,  '>': 0, '^': -1, 'v': 1}

    height = len(warehouse)
    width = len(warehouse[0])

    rx, ry = find_robot(warehouse)

    for move in moves:
        dxx, dyy = dx[move], dy[move]
        nx, ny = rx + dxx, ry + dyy

        # Check bounds
        if not (0 <= nx < width and 0 <= ny < height):
            continue

        target = warehouse[ny][nx]

        if target == '.':
            # Simple move
            warehouse[ry][rx], warehouse[ny][nx] = '.', '@'
            rx, ry = nx, ny

        elif target == 'O':
            # Attempt to push a chain of boxes
            chain = []
            cx, cy = nx, ny
            # Collect all consecutive boxes
            while 0 <= cx < width and 0 <= cy < height and warehouse[cy][cx] == 'O':
                chain.append((cx, cy))
                cx += dxx
                cy += dyy
            # Check that the cell after the last box is empty and in bounds
            if not (0 <= cx < width and 0 <= cy < height):
                continue
            if warehouse[cy][cx] != '.':
                continue

            # Push boxes from end to start
            for bx, by in reversed(chain):
                warehouse[by + dyy][bx + dxx] = 'O'
                warehouse[by][bx] = '.'

            # Move robot into first box's original position
            warehouse[ry][rx] = '.'
            warehouse[ny][nx] = '@'
            rx, ry = nx, ny
        # If target is wall (#) or anything else, do nothing


def calculate_gps_sum(warehouse):
    total = 0
    for y, row in enumerate(warehouse):
        for x, cell in enumerate(row):
            if cell == 'O':
                total += 100 * y + x
    return total


def main():
    warehouse, moves = parse_input('input.txt')
    move_robot(warehouse, moves)
    result = calculate_gps_sum(warehouse)
    print("Sum of GPS coordinates:", result)


if __name__ == "__main__":
    main()
