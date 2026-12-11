lines = open('input.txt').read().strip().splitlines()

acc = 2026

for line in lines:
    if "if" in line:
        exec(line + " else acc")
    else:
        exec(line)
print(acc)