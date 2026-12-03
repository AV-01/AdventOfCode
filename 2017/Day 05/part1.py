lines = list(map(int, open('input.txt').read().strip().split("\n")))

index = 0
steps = 0

while index < len(lines):
    lines[index]+=1
    index += lines[index]-1
    steps += 1

print(steps)