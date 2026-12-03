lines = open('input.txt').read().splitlines()

T = 0
for line in lines:
    line  = line.split()
    if len(line) == len(set(line)):
        T+=1

print(T)