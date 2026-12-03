lines = [(x[0],int(x[1:])) for x in open('input.txt').read().split(", ")]
dx,dy = 0,1
x,y = 0,0
l_to_r = [(0,1),(1,0),(0,-1),(-1,0)]
seen = set()
seen.add((0,0))
stop = False
for turn,move in lines:
    curr_pos = l_to_r.index((dx,dy))
    if turn == "R":
        dx,dy = l_to_r[(curr_pos+1)%4]
    else:
        dx,dy = l_to_r[(curr_pos-1)%4]
    for _ in range(move):
        x+=dx
        y+=dy
        if (x,y) in seen:
            print(abs(x) + abs(y))
            stop=True
            break
        else:
            seen.add((x,y))
    if stop:
        break