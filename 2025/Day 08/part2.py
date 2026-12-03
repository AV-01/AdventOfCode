lines = [list(map(int, x.split(','))) for x in open('input.txt').read().split("\n")]
import math


def get_dist(p1, p2):
    s = 0
    for i in range(3):
        s += (p1[i] - p2[i]) ** 2
    return math.sqrt(s)


all_connections = []
t = 0
for a in range(len(lines)):
    for b in range(a + 1, len(lines)):
        x = get_dist(lines[a], lines[b])
        all_connections.append((x, a, b))
        t += 1
all_connections.sort(key=lambda x: x[0])
connections_graph = []


def find_node(node):
    for c in range(len(connections_graph)):
        if node in connections_graph[c]:
            return c
    return -1

for i in range(len(all_connections)):
    dist, n1, n2 = all_connections[i]
    x = find_node(n1)
    y = find_node(n2)
    if x == -1 and y == -1:
        connections_graph.append({n1, n2})
    elif x >= 0 and y == -1:
        connections_graph[x].add(n2)
    elif x==-1 and y >= 0:
        connections_graph[y].add(n1)
    elif x != y:
        connections_graph[x].update(connections_graph[y])
        connections_graph.pop(y)
    if len(connections_graph[0]) == 1000:
        break

final_nodes = all_connections[i]
n1= lines[final_nodes[1]]
n2 = lines[final_nodes[2]]
print(n1[0] * n2[0])
# t=1
# for i in range(3):
#     t*=lengths[i]

