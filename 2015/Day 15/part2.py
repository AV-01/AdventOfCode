a = [a.replace(",", "").split() for a in open('input.txt').read().split('\n')]
ingredients = []
T = 100
for i in a:
    # i = [e.replace(",", "") for e in i]
    ingredients.append([int(i[e]) for e in (2,4,6,8,10)])

def generate_amounts(total, n):
    if n == 1:
        yield [total]
        return
    for i in range(total+1):
        for tail in generate_amounts(total-i, n-1):
            yield [i] + tail

c = 0
for a in generate_amounts(T, len(ingredients)):
    t = 1
    x=0
    for i in range(len(ingredients)):
        x += ingredients[i][4] * a[i]
    if x != 500:
        continue
    for prop in range(4):
        x = 0
        for i in range(len(ingredients)):
            x += ingredients[i][prop] * a[i]
        t *= max(0,x)
    if t > c:
        c = t

print(c)