lines = open("input.txt").read().strip().splitlines()

from collections import defaultdict

rules = defaultdict(list)

for line in lines:
    origin = line.split()[1]
    end = line.split()[7]
    rules[origin].append(end)

print(rules)

origins = set()
for i in rules:
    origins.add(i)

ends = set()
for i in rules.values():
    for element in i:
        ends.add(element)

for i in ends:
    try:
        origins.remove(i)
    except:
        continue


queue = list(origins)
visited = set()
queue.sort()
ans = ""
while queue:
    curr = queue.pop(0)
    if curr in visited:
        continue
    ans += curr
    print(curr)
    visited.add(curr)
    for i in rules[curr]:
        queue.append(i)
        print("queue", i)
    queue.sort()

print(ans)
