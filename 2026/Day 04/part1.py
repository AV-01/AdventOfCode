lines = open("input.txt").read().split()

total = 0
for line in lines:
    for k in range(1, len(line) + 1):
        ok = True
        for i in range(len(line)):
            for j in range(i + k, len(line), k):
                if line[i] != "?" and line[j] != "?" and line[i] != line[j]:
                    ok = False
        if ok:
            print(line, k)
            total += k
            break

print(total)
