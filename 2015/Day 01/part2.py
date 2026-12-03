floors = ([1 if x == "(" else -1 for x in open('input.txt').read()])
a = 0
for i in range(len(floors)):
    a += floors[i]
    if a < 0:
        print(i+1)
        break
