import sys
import os
# method 1: one line sol, very easy to write and works 10/10 times
if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")
lines = sys.stdin.read().splitlines()
for line in lines:
    sys.stdout.write(line)
    sys.stdout.write("\n")

# method 2: more ram efficient, as it handles line by line. good for one line too
# lines = []
# while True:
#     line = sys.stdin.readline()
#     if not line: break
#     lines.append(line.strip("\n"))