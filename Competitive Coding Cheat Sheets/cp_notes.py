"""
HPE CODEWARS MASTER CHEAT SHEET
Target: Hard Problems (Last 5)
Author: Team Python Specialist
"""

import sys
import os
import math
import heapq
import re
from collections import deque, Counter, defaultdict
from itertools import permutations, combinations, product

# =============================================================================
# 0. THE UNIVERSAL I/O TEMPLATE (COPY THIS FIRST)
# =============================================================================
def setup_io():
    # If input.txt exists (local), use it. Else (judge), use stdin.
    if os.path.exists("input.txt"):
        sys.stdin = open("input.txt", "r")

setup_io()

# FAST INPUT METHODS
# Use `input_data` generator for "Token" based problems (Grids, Math)
def get_input_generator():
    input_data = sys.stdin.read().split()
    if not input_data: return iter([])
    return iter(input_data)

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")
input_data = sys.stdin.read().split()

# Use `lines` for String Parsing / Line-based problems
def get_lines():
    return sys.stdin.read().splitlines()

# FAST OUTPUT
def out(val):
    sys.stdout.write(str(val) + "\n")

# =============================================================================
# 1. GRID & GRAPH ALGORITHMS (CRITICAL FOR PROBLEMS 18-30)
# =============================================================================

def bfs_shortest_path(grid, start, end, walls="#"):
    """
    Finds shortest path in an unweighted grid (Maze).
    start/end: tuples (row, col)
    grid: List of strings or List of Lists
    """
    rows, cols = len(grid), len(grid[0])
    queue = deque([(start, 0)]) # ( (r,c), distance )
    seen = {start}

    # Directions: Up, Down, Left, Right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    # For Diagonals add: [(-1, -1), (-1, 1), (1, -1), (1, 1)]

    while queue:
        (r, c), dist = queue.popleft()

        if (r, c) == end:
            return dist

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            # Check Bounds and Walls
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] not in walls and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    queue.append(((nr, nc), dist + 1))
    return -1 # Path not found

def dijkstra_weighted_grid(grid, start, end):
    """
    Shortest path when movement costs vary (e.g. Mud = 5, Road = 1).
    grid: 2D array of integers (costs)
    """
    rows, cols = len(grid), len(grid[0])
    pq = [(0, start)] # (cost, (r, c)) - Priority Queue sorts by cost
    visited = set()

    while pq:
        cost, (r, c) = heapq.heappop(pq)

        if (r, c) in visited: continue
        visited.add((r, c))

        if (r, c) == end:
            return cost

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                new_cost = cost + grid[nr][nc] # Add cost of entering cell
                heapq.heappush(pq, (new_cost, (nr, nc)))
    return -1

def flood_fill(grid, r, c, target_char, replace_char):
    """
    Fills a connected area (like Paint Bucket tool).
    """
    rows, cols = len(grid), len(grid[0])
    if grid[r][c] != target_char: return

    stack = [(r, c)]
    while stack:
        curr_r, curr_c = stack.pop()
        # replacing it here is too slow, causes potential issues with duplicates
        # grid[curr_r][curr_c] = replace_char

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = curr_r + dr, curr_c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == target_char:
                    stack.append((nr, nc))
                    # replcaing it here helps us avoid repitition
                    grid[nr][nc] = replace_char

# =============================================================================
# 2. BACKTRACKING (FOR PUZZLES / SUDOKU / PLACEMENT)
# =============================================================================

def solve_backtrack(board):
    """
    Generic template for "Place X items on board" or "Sudoku".
    """
    # 1. Find next empty spot
    empty = find_empty(board)
    if not empty:
        return True # Solved!
    row, col = empty

    # 2. Try all possibilities (1-9, or characters, etc)
    for num in range(1, 10):
        if is_valid(board, num, row, col):
            board[row][col] = num

            if solve_backtrack(board): # Recurse
                return True

            board[row][col] = 0 # Backtrack (Undo)

    return False

def is_valid(board, num, row, col):
    # Implement problem-specific logic (e.g., check row/col/box)
    pass

def find_empty(board):
    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] == 0: return (r, c)
    return None

# =============================================================================
# 3. MATH & GEOMETRY (CRITICAL FOR PROBLEMS 25+)
# =============================================================================

def sieve_of_eratosthenes(limit):
    """Returns list of Booleans where primes[i] is True."""
    primes = [True] * (limit + 1)
    primes[0] = primes[1] = False
    for i in range(2, int(math.isqrt(limit)) + 1):
        if primes[i]:
            for j in range(i*i, limit + 1, i):
                primes[j] = False
    return primes

def shoelace_area(coords):
    """
    Calculates area of ANY polygon given (x,y) vertices in order.
    coords: [(x1,y1), (x2,y2), ...]
    """
    n = len(coords)
    area = 0.0
    for i in range(n):
        j = (i + 1) % n
        area += coords[i][0] * coords[j][1]
        area -= coords[j][0] * coords[i][1]
    return abs(area) / 2.0

def line_intersection(p1, p2, p3, p4):
    """
    Finds intersection of Line(p1, p2) and Line(p3, p4).
    Returns (x, y) or None if parallel.
    """
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    x4, y4 = p4

    denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if denom == 0: return None # Parallel

    px = ((x1*y2 - y1*x2)*(x3 - x4) - (x1 - x2)*(x3*y4 - y3*x4)) / denom
    py = ((x1*y2 - y1*x2)*(y3 - y4) - (y1 - y2)*(x3*y4 - y3*x4)) / denom
    return (px, py)

def base_conversion(num_str, from_base, to_base):
    # Convert TO decimal
    n = int(num_str, from_base)
    # Convert FROM decimal
    if n == 0: return "0"
    digits = []
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    while n:
        digits.append(chars[n % to_base])
        n //= to_base
    return "".join(digits[::-1])

# =============================================================================
# 4. STRING PARSING (REGEX)
# =============================================================================

def parse_strings(text):
    # Find all integers (including negative): "-50", "3"
    nums = list(map(int, re.findall(r'-?\d+', text)))

    # Find all words
    words = re.findall(r'[a-zA-Z]+', text)

    # Split by multiple delimiters (comma, space, semicolon)
    tokens = re.split(r'[;,\s]+', text)

    return nums, words, tokens

def check_anagram(s1, s2):
    return Counter(s1) == Counter(s2)

def is_palindrome(s):
    # Ignore spaces/case for strict palindrome check
    clean = "".join(filter(str.isalnum, s)).lower()
    return clean == clean[::-1]

# =============================================================================
# 5. DYNAMIC PROGRAMMING (OPTIMIZATION)
# =============================================================================
# 1. Define your data
w = [2, 3, 4, 5]      # Weights of 4 items
v = [3, 4, 5, 6]      # Values of those items
cap = 5               # Max weight capacity

# 2. Call the function
max_value = knapsack(w, v, cap)

# 3. Print the result
print(f"Maximum Value: {max_value}")
# Output: 7 (Item with weight 2 + Item with weight 3)
def knapsack(weights, values, capacity):
    """
    Maximize value within capacity.
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(values[i-1] + dp[i-1][w-weights[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]
    return dp[n][capacity]

# 1. Memory Optimized (1D Array)Uses a single array dp of size capacity + 1. We iterate backwards to ensure each item is only counted once per capacity level.
# Space Complexity: $O(capacity)

def knapsack_optimized(weights, values, capacity):
    # dp[w] = max value for capacity w
    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        # Iterate backwards to avoid using the same item twice
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], values[i] + dp[w - weights[i]])

    return dp[capacity]

# 2. With Item Tracking (Reconstruction)
# Requires the full 2D table to backtrack and find which items were selected.
# Space Complexity: O(n * capacity)
def knapsack_with_items(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # 1. Build the DP Table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(values[i-1] + dp[i-1][w-weights[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]

    # 2. Backtrack to find items
    selected_items = []
    w = capacity
    for i in range(n, 0, -1):
        # If value came from the current item (top vs top-left logic)
        if dp[i][w] != dp[i-1][w]:
            selected_items.append(i - 1) # Store index (0-based)
            w -= weights[i-1]

    selected_items.reverse() # Optional: order by original index
    return dp[n][capacity], selected_items

# Usage:
# max_val, items = knapsack_with_items([2, 3, 4], [3, 4, 5], 5)
# print(f"Value: {max_val}, Indices: {items}")
def grid_paths_count(rows, cols):
    """
    Count ways to reach bottom-right from top-left.
    """
    dp = [[0] * cols for _ in range(rows)]

    # Initialize first row and col
    for r in range(rows): dp[r][0] = 1
    for c in range(cols): dp[0][c] = 1

    for r in range(1, rows):
        for c in range(1, cols):
            dp[r][c] = dp[r-1][c] + dp[r][c-1]
    print(dp)
    return dp[rows-1][cols-1]
# =============================================================================
# 6. HOW TO RUN
# =============================================================================
if __name__ == "__main__":
    # 1. Setup Input
    itr = get_input_generator() # For token based
    # lines = get_lines()       # For line based

    try:
        # Example Loop for standard problem
        while True:
            t = next(itr)
            if t == '0' or t == 'END': break

            # YOUR LOGIC HERE
            out(f"Processed: {t}")

    except StopIteration:
        pass