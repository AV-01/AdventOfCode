


import sys, os
if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")
input_data = sys.stdin.read().split()
# 1. AUTO-DETECT INPUT (Put this at the very top)
if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")

# --- CHOOSE ONE METHOD BELOW (Do not run all at once) ---

# METHOD 1: The "Standard" (Best for 90% of problems)
# Fast, easy, handles newlines automatically.
# Use for: String parsing, simple lists.
lines = sys.stdin.read().splitlines()
for line in lines:
    sys.stdout.write(line + "\n")

# METHOD 2: The "RAM Saver" (Best for Massive Data)
# Process one line at a time. DO NOT store in a list.
# Use for: Huge logs, simulation steps where history doesn't matter.
while True:
    line = sys.stdin.readline()
    if not line: break # EOF

    # Process immediately, then print output
    clean_line = line.strip()
    sys.stdout.write(clean_line + "\n")

# METHOD 3: The "Tokenizer" (Best for Hard Math/Grids)
# Ignores lines entirely. Just gives you the next word/number.
# Use for: Graphs, Grids (Problem 18+), "Read N integers"
input_data = sys.stdin.read().split()
iterator = iter(input_data)

try:
    while True:
        token = next(iterator) # Gets "10", then "20", etc.
        # N = int(token)
        # grid = [next(iterator) for _ in range(N)]
        sys.stdout.write(token + "\n")
except StopIteration:
    pass