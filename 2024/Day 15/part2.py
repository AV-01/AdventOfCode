import sys

# Increase recursion depth just in case, though iterative BFS is safer
sys.setrecursionlimit(2000)

def solve():
    # 1. Parse and Expand Input
    with open("input.txt") as f:
        raw_grid, moves = f.read().split("\n\n")

    grid = []
    robot_pos = None

    # Expansion Logic
    for r, line in enumerate(raw_grid.splitlines()):
        new_row = []
        for c, char in enumerate(line):
            if char == "#":
                new_row.extend(["#", "#"])
            elif char == "O":
                new_row.extend(["[", "]"])
            elif char == ".":
                new_row.extend([".", "."])
            elif char == "@":
                robot_pos = (r, c * 2)
                new_row.extend(["@", "."])
        grid.append(new_row)

    moves = moves.replace("\n", "")
    R = len(grid)
    C = len(grid[0])

    # Direction mapping
    dirs = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}

    # 2. Movement Logic
    for move in moves:
        dr, dc = dirs[move]
        r, c = robot_pos
        nr, nc = r + dr, c + dc

        target_char = grid[nr][nc]

        if target_char == "#":
            continue

        elif target_char == ".":
            # Simple move
            grid[r][c] = "."
            grid[nr][nc] = "@"
            robot_pos = (nr, nc)

        elif target_char in ["[", "]"]:
            # BOX PUSHING LOGIC

            # Horizontal is simple (like Part 1)
            if dr == 0:
                # Scan ahead to see if we can push
                cr, cc = nr, nc
                while grid[cr][cc] in ["[", "]"]:
                    cc += dc

                if grid[cr][cc] == ".":
                    # We found a gap, shift everything
                    while cc != nc:
                        grid[cr][cc] = grid[cr][cc-dc]
                        cc -= dc
                    grid[nr][nc] = "@"
                    grid[r][c] = "."
                    robot_pos = (nr, nc)

            # Vertical is complex (Tree dependency)
            else:
                # BFS to find all connected box parts
                queue = [(nr, nc)]
                seen = set()
                # We need to add the other half of the initial box
                if grid[nr][nc] == "[":
                    queue.append((nr, nc + 1))
                    seen.add((nr, nc))
                    seen.add((nr, nc + 1))
                else: # "]"
                    queue.append((nr, nc - 1))
                    seen.add((nr, nc))
                    seen.add((nr, nc - 1))

                all_boxes = [] # List of (r, c, char)
                blocked = False

                idx = 0
                while idx < len(queue):
                    cr, cc = queue[idx]
                    idx += 1

                    all_boxes.append((cr, cc, grid[cr][cc]))

                    # Check what is directly ABOVE/BELOW this part
                    tr, tc = cr + dr, cc
                    char_at_target = grid[tr][tc]

                    if char_at_target == "#":
                        blocked = True
                        break

                    if char_at_target != "." and (tr, tc) not in seen:
                        seen.add((tr, tc))
                        queue.append((tr, tc))

                        # Add the OTHER half of this new box
                        if char_at_target == "[":
                            if (tr, tc+1) not in seen:
                                seen.add((tr, tc+1))
                                queue.append((tr, tc+1))
                        elif char_at_target == "]":
                            if (tr, tc-1) not in seen:
                                seen.add((tr, tc-1))
                                queue.append((tr, tc-1))

                if not blocked:
                    # Move everything
                    # 1. Clear old positions (critical to avoid self-overwrite issues)
                    # We collected all box parts in `seen`
                    grid_copy = [row[:] for row in grid] # Backup for values

                    for br, bc in seen:
                        grid[br][bc] = "."

                    # 2. Write new positions
                    for br, bc in seen:
                        val = grid_copy[br][bc]
                        grid[br+dr][bc] = val

                    # 3. Move Robot
                    grid[r][c] = "."
                    grid[nr][nc] = "@"
                    robot_pos = (nr, nc)

    # 3. Calculate GPS Sum
    total = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == "[":
                total += 100 * r + c

    print(total)

solve()