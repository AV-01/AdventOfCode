lines = open('input.txt').read().splitlines()

ans = 0

for line in lines:
    first = 0
    last = 0
    for i in range(len(line)):
        if line[i].isdigit():
            first = int(line[i])
            break
    for i in range(len(line) - 1, -1, -1):
        if line[i].isdigit():
            last = int(line[i])
            break
    ans += first*10 + last

print(ans)