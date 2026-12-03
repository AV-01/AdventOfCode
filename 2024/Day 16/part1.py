import heapq

# 1. Parse Grid
with open("input.txt") as f:
    grid = [list(line.strip()) for line in f]

rows, cols = len(grid), len(grid[0])
start, end = None, None

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'S': start = (r, c)
        elif grid[r][c] == 'E': end = (r, c)

# 2. Dijkstra Algorithm
# Queue: (Cost, r, c, dr, dc) -> Start facing East (0, 1)
pq = [(0, start[0], start[1], 0, 1)]
visited = set()

min_cost = float('inf')

while pq:
    cost, r, c, dr, dc = heapq.heappop(pq)

    # State tracking: (r, c, dr, dc)
    # If we've been here with a lower cost, skip
    if (r, c, dr, dc) in visited:
        continue
    visited.add((r, c, dr, dc))

    # Check bounds (Wall check)
    if grid[r][c] == '#':
        continue

    # Found End?
    if (r, c) == end:
        min_cost = cost
        break

    # 3. Transitions

    # Option A: Move Forward (Cost + 1)
    heapq.heappush(pq, (cost + 1, r + dr, c + dc, dr, dc))

    # Option B: Turn Clockwise (Cost + 1000)
    # (dr, dc) -> (dc, -dr)  e.g., (0, 1) East -> (1, 0) South
    heapq.heappush(pq, (cost + 1000, r, c, dc, -dr))

    # Option C: Turn Counter-Clockwise (Cost + 1000)
    # (dr, dc) -> (-dc, dr) e.g., (0, 1) East -> (-1, 0) North
    heapq.heappush(pq, (cost + 1000, r, c, -dc, dr))

print(min_cost)