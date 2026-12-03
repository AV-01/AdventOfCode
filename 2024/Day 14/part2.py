# import statistics
# Parse input
import re
robots = []
with open("input.txt") as f:
    for line in f:
        # p=0,4 v=3,-3 -> (0, 4, 3, -3)
        robots.append(list(map(int, re.findall(r"-?\d+", line))))

W, H = 101, 103
min_safety = float('inf')
best_t = 0
# Search loop
for t in range(10000):
    print(t)
    # Calculate positions at time t
    xs = [(r[0] + r[2] * t) % W for r in robots]
    ys = [(r[1] + r[3] * t) % H for r in robots]

    # Calculate Variance (spread)
    # If robots are clustered for the tree, variance drops significantly
    # Manual variance calculation if 'statistics' is missing
    mean_x = sum(xs) / len(xs)
    var_x = sum((x - mean_x) ** 2 for x in xs) / len(xs)
    # var_x = statistics.variance(xs)
    # var_y = statistics.variance(ys)
    mean_y = sum(ys) / len(ys)
    var_y = sum((y - mean_y) ** 2 for y in ys) / len(ys)
    # Heuristic: sum of variances
    current_safety = var_x + var_y

    if current_safety < min_safety:
        min_safety = current_safety
        best_t = t

        # Optional: Print grid to verify
        # (Only prints when we find a NEW lowest variance)
        print(f"--- Possible Tree at t={t} (Variance: {current_safety:.2f}) ---")
        grid = [['.' for _ in range(W)] for _ in range(H)]
        for x, y in zip(xs, ys):
            grid[y][x] = '#'
        for row in grid:
            print("".join(row))

print(f"Algorithm found best candidate at t={best_t}")