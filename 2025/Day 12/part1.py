lines = [x.split() for x in open('input.txt').read().split("\n")]

presents = {}
maxI = 0
def area(p):
    r = 0
    for i in p:
        for j in i:
            r += 1 if j == "#" else 0
    return r

def sum_area(j):
    r = 0
    print(j)
    # for o in j:

        # r += o
    return j

for i in range(len(lines)):
    if lines[i] == []:
        maxI = i
for i in range(0, (maxI+1)//5):
    # print(lines[i*5:i*5+4])
    # presents[int(lines[i * 5][0].replace(":", ""))] = [[1 if o == "#" else 0 for o in p[0]] for p in lines[i * 5:i * 5 + 4][1:4]]
    presents[int(lines[i * 5][0].replace(":", ""))] = sum([area(p) for p in lines[i * 5:i * 5 + 4][1:4]])

print(presents)
trees = [[x.replace(":","") for x in p ] for p in lines[maxI+1:]]
T = 0
for i in trees:
    e = i[0].split("x")
    total_area = int(e[0]) * int(e[1])
    required_area = 0
    for j in range(1, len(i)):
        required_area += int(i[j]) * presents[j-1]
    if required_area <= total_area:
        T += 1

print(T)