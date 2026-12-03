# one line solution!!
print(sum([2*x + 2*y + 2*z + x*y*z - 2*max(x,y,z) for x,y,z in [list(map(int,x.split("x"))) for x in open('input.txt').read().split("\n")]]))
