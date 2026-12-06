lines = open("input.txt").read().strip().split()
lines = [x.replace("[", "").replace("]", "") for x in lines]

visited = set()
queue = ['0']
while queue:
    curr = queue.pop(0)
    visited.add(curr)
    for i in lines:
        x = curr
        if len(i) == 1:
            if x == "0":
                x = i
            else: 
                x += i
        elif i[0] == "*":
            x = str(int(x) * int(i[1:]))
        elif i[0] == "/":
            x = str(int(x) // int(i[1:]))
        elif "->" in i:
            a, b = i.split("->")
            x = x.replace(a, b)
        elif i == "bksp":
            x = x[: len(x) - 1]
            if x == "":
                x = "0"
        elif i == "oct":
            temp = oct(int(x)).replace("0o", "")
            x = temp
        if len(x) > 4:
            continue
        else:
            if x not in visited:
                queue.append(x)
a = 0
for i in visited:
    try:
        a += int(i)
    except:
        continue
print(lines)
print(a)
