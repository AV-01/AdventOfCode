lines = open("input.txt").read().split()

s = "".join(lines)

print(s)

for k in range(1, len(s) + 1):
    good = True
    for start in range(k):
        group = s[start::k].replace("?", "")
        if len(set(group)) > 1:
            good = False
    if good:
        print(k)
        break
