lines = open('input.txt').read().split("\n")
t = 0

for line in lines:
    v = 0
    has_double = False  # has at least one letter that appears that twice in a row. example: aa, bb, cc, or dd
    not_naughty = True  # doesn't have ab, cd, pq, or xy
    for i in range(len(line)-1):
        c = line[i]
        if c in list("aeiou"):
            v += 1
        if c == line[i+1]:
            has_double = True
        if str(c+line[i+1]) in ["ab", "cd", "pq", "xy"]:
            not_naughty = False
    if c := line[len(line)-1] in list("aeiou"):
        v += 1
    if v >= 3 and has_double and not_naughty:
        t += 1

print(t)
