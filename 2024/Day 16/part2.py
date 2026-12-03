import heapq
from collections import deque

def solve():
    with open("input.txt") as f:
        grid = [list(line.strip()) for line in f]

    rows, cols = len(grid), len(grid[0])
    start, end = None, None

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'S': start = (r, c)
            elif grid[r][c] == 'E': end = (r, c)

    # State: (r, c, dr, dc)
    # PQ: (cost, r, c, dr, dc)
    pq = [(0, start[0], start[1], 0, 1)] # Start facing East
    lowest_cost = {(start[0], start[1], 0, 1): 0}
    backtrack = {} # Map state -> list of prev_states
    best_cost = float('inf')
    end_states = set()

    while pq:
        cost, r, c, dr, dc = heapq.heappop(pq)

        # Optimization: If we already found a cheaper way to THIS specific state, skip
        # (But if it's EQUAL, we must process it to record the backtrack)
        if cost > lowest_cost.get((r, c, dr, dc), float('inf')):
            continue

        # Found End?
        if (r, c) == end:
            if cost < best_cost:
                best_cost = cost
                end_states = set()
            if cost == best_cost:
                end_states.add((r, c, dr, dc))
            continue

        # Explore Neighbors
        next_steps = [
            (cost + 1, r + dr, c + dc, dr, dc),      # Forward
            (cost + 1000, r, c, dc, -dr),            # Turn Clockwise
            (cost + 1000, r, c, -dc, dr)             # Turn Counter-Clockwise
        ]

        for new_cost, nr, nc, ndr, ndc in next_steps:
            if grid[nr][nc] == '#': continue

            new_state = (nr, nc, ndr, ndc)
            lowest = lowest_cost.get(new_state, float('inf'))

            # Case 1: Found a CHEAPER path
            if new_cost < lowest:
                lowest_cost[new_state] = new_cost
                backtrack[new_state] = {(r, c, dr, dc)} # Reset history
                heapq.heappush(pq, (new_cost, nr, nc, ndr, ndc))

            # Case 2: Found an EQUAL path (Alternative optimal route)
            elif new_cost == lowest:
                if new_state not in backtrack:
                    backtrack[new_state] = set()
                backtrack[new_state].add((r, c, dr, dc)) # Append history

    # 2. Backtrack to find all unique tiles
    states_queue = deque(end_states)
    seen_states = set(end_states)
    unique_tiles = set()

    while states_queue:
        key = states_queue.popleft()
        r, c, _, _ = key
        unique_tiles.add((r, c))

        if key in backtrack:
            for prev in backtrack[key]:
                if prev not in seen_states:
                    seen_states.add(prev)
                    states_queue.append(prev)

    print("Part 1:", best_cost)
    print("Part 2:", len(unique_tiles))

solve()