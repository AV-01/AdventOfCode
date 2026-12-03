lines = open('input.txt').read().split("\n")
spaces_removed = [[y.strip() for y in x.split(" ")] for x in lines]
lines = []
for line in spaces_removed:
    temp = []
    for char in line:
        if char == '':
            continue
        try:
            temp.append(int(char))
        except:
            temp.append(char)
    lines.append(temp)

mega_t = 0
for x in range(len(lines[0])):
    op = lines[-1][x]
    if op == "+":
        t=0
        for i in range(len(lines)-1):
            t += lines[i][x]
        mega_t += t
    else:
        t=1
        for i in range(len(lines)-1):
            t *= lines[i][x]
        mega_t += t
    print(t)
print(mega_t)