lines = [list(map(int, x.split(','))) for x in open('input.txt').read().split("\n")]
x = [a[0] for a in lines]
y = [a[1] for a in lines]
rank_x = [x for x in range(len(x))]
print(rank_x)