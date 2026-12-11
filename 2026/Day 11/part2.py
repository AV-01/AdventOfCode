lines = open('input.txt').read().strip().splitlines()

total = 0
for orig in range(0, 1_000 + 1):
    acc = orig
    for line in lines:
        if "if" in line:
            exec(line + " else acc")
        else:
            exec(line)
    if acc == 2026:
        print(orig)
print(total)