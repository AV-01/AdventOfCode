lines = open('input.txt').read().splitlines()

T = 0

for line in lines:
    simplified = line.replace('[', ',').replace(']', ',').split(',')
    in_brackets = []
    out_brackets = []
    for ind, word in enumerate(simplified):
        if ind % 2 == 1:
            in_brackets.append(word)
        if ind % 2 == 0:
            out_brackets.append(word)

    xyx = []
    yxy = []

    for word in in_brackets:
        for i in range(0, len(word)-3 + 1):
            sub_word = word[i:i+3]
            if sub_word[0] == sub_word[2]:
                xyx.append(sub_word)
                temp = sub_word[1] + sub_word[0] + sub_word[1]
                yxy.append(temp)

    valid_ip = False
    for word in out_brackets:
        for i in range(0, len(word)-3 + 1):
            sub_word = word[i:i+3]
            if sub_word in yxy:
                valid_ip = True

    # print(line, valid_ip)
    if valid_ip:
        T += 1
print(T)