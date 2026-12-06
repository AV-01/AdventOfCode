lines = open("input.txt").read().strip().split()
# lines = [x.replace("[", "").replace("]", "") for x in lines]
from collections import defaultdict

connections = defaultdict(list)
for line in lines:
    a, b = line.split('-')
    b = b.split(',')
    for letter in b:
        connections[a].append(letter)
        connections[letter].append(a)

curr_connections = list(connections.keys())
while len(curr_connections) != 1:
    for curr in curr_connections[:]:
        if len(connections[curr]) != 4:
            curr_connections.remove(curr)
    for curr in curr_connections:
        new_output = []
        for thing in connections[curr]:
            if thing in curr_connections:
                new_output.append(thing)
        connections[curr] = new_output

print(curr_connections)
# print(connections)
# print(lines)