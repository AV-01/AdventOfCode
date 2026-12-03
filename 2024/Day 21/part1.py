codes_to_type = open("input.txt").read().split('\n')

keypad_nums = [[7, 8, 9], [4, 5, 6], [1, 2, 3], [None, 0, 'A']]
keypad_coords = {}
for r in range(len(keypad_nums)):
    for c in range(len(keypad_nums[0])):
        if (x:=keypad_nums[r][c]) == None: continue
        keypad_coords[str(x)] = (r,c)

moves_one = []
print(keypad_coords)
for code in codes_to_type:
    all_possible_paths = []
    temp = ""
    cr,cc = (3,2)
    for curr_char in code:
        tr,tc = keypad_coords[curr_char]
        dr,dc = tr-cr,tc-cc
        if dr<0: temp += '^'*(-1*dr)
        else: temp += 'v'*(dr)
        if dc<0: temp += '<'*(-1*dc)
        else: temp += '>'*(dc)
        temp+="A"
        cr,cc=tr,tc
    print(temp)