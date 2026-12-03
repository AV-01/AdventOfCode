import sys,os

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")


lines = sys.stdin.read().split()
w,h = list(map(int, lines[0].split()))
maze = [x.split() for x in lines[1:h+1]]
coords = lines[h+1:len(lines)-1]
converted_coords = []
for c in coords:
    transform = [(int(x.split(",")[0]),int(x.split(",")[1])) for x in c[1:len(c)-1].split(")(")]
    converted_coords.append(transform)

print(converted_coords)
def solve_maze(maze, start, end):
    directions = [(0,1), (1,0), (0,-1), (-1,0)]

