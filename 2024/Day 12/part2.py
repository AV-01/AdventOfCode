lines = [[x for x in y] for y in open('input.txt').read().split("\n")]

def in_bounds(r,c):
    return 0 <= r < len(lines) and 0<=c<len(lines[0])

def count_corners(r, c):
    # Directions for the 4 corners: (dr, dc) pairs for the two orthogonal neighbors
    # e.g., (-1, 0) is UP, (0, -1) is LEFT
    corners = 0
    val = lines[r][c]

    # corner_checks is list of: (dr1, dc1), (dr2, dc2) representing two sides of a corner
    # Top-Left, Top-Right, Bottom-Right, Bottom-Left
    corner_checks = [
        ((-1, 0), (0, -1)), # UP, LEFT
        ((-1, 0), (0, 1)),  # UP, RIGHT
        ((1, 0), (0, 1)),   # DOWN, RIGHT
        ((1, 0), (0, -1))   # DOWN, LEFT
    ]

    for (dr1, dc1), (dr2, dc2) in corner_checks:
        # 1. Get neighbors
        p1 = lines[r + dr1][c + dc1] if in_bounds(r + dr1, c + dc1) else None
        p2 = lines[r + dr2][c + dc2] if in_bounds(r + dr2, c + dc2) else None
        # Diagonal
        diag = lines[r + dr1 + dr2][c + dc1 + dc2] if in_bounds(r + dr1 + dr2, c + dc1 + dc2) else None

        # 2. Check Conditions
        # External: Both orthogonal neighbors are different
        if p1 != val and p2 != val:
            corners += 1
        # Internal: Both orthogonal are same, but diagonal is different
        elif p1 == val and p2 == val and diag != val:
            corners += 1

    return corners

T = 0
visited = set()
for r in range(len(lines)):
    for c in range(len(lines[0])):
        if (r,c) in visited:
            continue
        curr_val = lines[r][c]
        queue = [(r, c)]
        visited.add((r, c))
        area = 0
        sides = 0
        while queue:
            cr,cc = queue.pop(0)
            area += 1
            sides += count_corners(cr, cc)
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = cr + dr, cc + dc
                if 0<=nr<len(lines) and 0<=nc<len(lines[0]):
                    if lines[nr][nc] == curr_val and not (nr,nc) in visited:
                        queue.append((nr,nc))
                        visited.add((nr,nc))
        T += area*sides

print(T)