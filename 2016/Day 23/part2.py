lines = open('input.txt').read().split('\n')
i = 0
vals = {'a':1}
while i < len(lines):
    comm = lines[i].split()
    if comm[0] == "inc":
        vals[comm[1]] = vals.get(comm[1], 0) + 1
        i += 1
    elif comm[0] == "tpl":
        vals[comm[1]] = vals.get(comm[1], 0) * 3
        i += 1
    elif comm[0] == "hlf":
        vals[comm[1]] = vals.get(comm[1], 0) / 2
        i += 1
    elif comm[0] == "jmp":
        # vals[comm[1]] = vals.get(comm[1], 0) // 2
        i += eval(comm[1])
    elif comm[0] == "jie":
        if vals.get(comm[1].replace(",",""), 0) % 2 == 0:
            i += eval(comm[2])
        else:
            i+=1
    elif comm[0] == "jio":
        if vals.get(comm[1].replace(",",""), 0) == 1:
            i += eval(comm[2])
        else:
            i+=1
    else:
        print(comm)

print(vals['b'])