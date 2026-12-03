lines = open('input.txt').read().splitlines()

T = 0

for line in lines:
    brackets = line.replace('[',',').replace(']',',').split(',')
    valid_ip = True
    has_abba = False
    for ind, word in enumerate(brackets):
        if ind % 2 == 1:
            for i in range(0, len(word)-4 + 1):
                subword = word[i:i+4]
                if subword == subword[::-1] and subword[0] != subword[1]:
                    valid_ip = False
        if ind % 2 == 0:
            for i in range(0, len(word)-4 + 1):
                subword = word[i:i+4]
                if subword == subword[::-1] and subword[0] != subword[1]:
                    has_abba = True

    if valid_ip and has_abba:
        # print(line)
        T += 1

print(T)