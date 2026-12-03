lines = [x.split() for x in open('input.txt').read().split("\n")]

data = {}
for line in lines:
    data[line[0].replace(":","")] = [x for x in line[1:]]


def find_path(graph, start, end, path=[]):
    path = path + [start]
    if start == end:
        return [path]
    if start not in graph:
        return []
    paths = []
    for node in graph[start]:
        if node not in paths:
            newpath = find_path(graph, node, end, path)
            for path in newpath:
                paths.append(path)
    return paths

all_paths = find_path(data, "you", "out")
print(len(all_paths))