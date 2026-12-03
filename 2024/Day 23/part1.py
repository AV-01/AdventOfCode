from collections import defaultdict

lines = list(map(lambda x:x.split('-'), open('input.txt').read().splitlines()))

connections = defaultdict(set)

for a, b in lines:
    connections[a].add(b)
    connections[b].add(a)

print(connections)
triangles = set()

for key, value in connections.items():
    value = list(value)
    for n1 in range(0,len(value)):
        for n2 in range(n1+1, len(value)):
            node1 = value[n1]
            node2 = value[n2]
            if node1 in connections[node2]:
                temp = [key, node1, node2]
                temp.sort()
                triangles.add( tuple(temp) )

t = 0
for triangle in triangles:
    for node in triangle:
        if node[0] == 't':
            t+=1
            break

print(t)
