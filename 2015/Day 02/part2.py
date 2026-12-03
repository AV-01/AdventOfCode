# one line solution again!!! i am amazing with these!!!
print(sum([2*x*y + 2*y*z + 2*x*z + min(x*y,y*z,x*z) for x,y,z in [list(map(int,x.split("x"))) for x in open('input.txt').read().split("\n")]]))
