lines = [[x for x in y] for y in open('input.txt').read().split("\n")]
chars = set(y for y in open('input.txt').read().replace("\n", ""))


# for a in lines:
#     for b in a:
#         chars.add(b)


def get_num_neighbors(r, c):
    """
    actually counts "non neighbors" for perimeter!
    :param r: row
    :param c: column
    :return: number of non neighbors(stuff around that's different
    """
    drc = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    num_neighbors = 0
    for d in drc:
        dr = d[0]
        dc = d[1]
        if 0 <= r + dr < len(lines) and 0 <= c + dc < len(lines[0]) and lines[r + dr][c + dc] == lines[r][c]:
            continue
        num_neighbors += 1
    return num_neighbors


T = 0
visited = set()
for r in range(len(lines)):
    for c in range(len(lines[0])):
        if (r,c) in visited:
            continue
        curr_val = lines[r][c]
        queue = [(r, c)]
        visited.add((r, c))
        area = 0
        perimeter = 0
        while queue:
            cr,cc = queue.pop(0)
            area += 1
            perimeter += get_num_neighbors(cr, cc)
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = cr + dr, cc + dc
                if 0<=nr<len(lines) and 0<=nc<len(lines[0]):
                    if lines[nr][nc] == curr_val and not (nr,nc) in visited:
                        queue.append((nr,nc))
                        visited.add((nr,nc))
        T += area*perimeter

print(T)