line = open('input.txt').read().strip()
N = len(line)
T = 0
for i in range(N):
    if line[i] == line[i-N//2]:
        T += int(line[i])

print(T)