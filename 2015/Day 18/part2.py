curr_lights = [[1 if x == "#" else 0 for x in y] for y in open('input.txt').read().split('\n')]
w, h = len(curr_lights[0]), len(curr_lights)
next_lights = [[0] * w for _ in range(h)]
TOTAL_STEPS = 100
# FUCK MEMORY ALLOCATION IN PYTHON!!! WHY IS EVERYTHING A COPY AND NOT A NEW OBJECT!!
# context: i did
# next_lights = [[0]*w] * h
# and it made h copies of the same list... so it all went to one memory address
# sob
def get_value_at_coord(graph_list, r, c):
    if [r,c] in [[0,0], [0,w-1], [h-1,w-1], [h-1,0]]:
        return 1
    if 0 <= r < h and 0 <= c < w:
        return graph_list[r][c]
    return 0


def num_neighbors_on(graph_list, r, c):
    neighbors_on = 0
    for dr in range(-1, 2):
        for dc in range(-1, 2):
            if dr == 0 and dc == 0:
                continue
            neighbors_on += get_value_at_coord(graph_list, r + dr, c + dc)
    return neighbors_on

for _ in range(TOTAL_STEPS):
    for row_i in range(h):
        for col_i in range(w):
            # check on case first
            if get_value_at_coord(curr_lights, row_i, col_i) == 1:
                if num_neighbors_on(curr_lights, row_i, col_i) in [2,3]:
                    next_lights[row_i][col_i] = 1
                else:
                    next_lights[row_i][col_i] = 0
            elif get_value_at_coord(curr_lights, row_i, col_i) == 0:
                if num_neighbors_on(curr_lights, row_i, col_i) == 3:
                    next_lights[row_i][col_i] = 1
                else:
                    next_lights[row_i][col_i] = 0
    curr_lights = next_lights
    next_lights = [[0] * w for _ in range(h)]

num_on = 0
for r,c in [[0,0], [0,w-1], [h-1,w-1], [h-1,0]]:
    curr_lights[r][c] = 1
for line in curr_lights:
    for char in line:
        # print("." if char == 0 else "#",end="")
        num_on += char
    # print()
print(num_on)