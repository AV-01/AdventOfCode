from collections import Counter

lines = open('input.txt').read().splitlines()
T = 0
for line in lines:
    checksum = line.split('[')[1].replace(']','')
    phrase = line.split('[')[0]
    real_phrase = ''
    thing_to_add = ''
    for letter in phrase:
        if not letter.isdigit() and not letter == '-':
            real_phrase += letter
        if letter.isdigit():
            thing_to_add += letter

    counted = Counter(real_phrase)

    i = 0
    ans = ''
    counted = dict(sorted(counted.items(), key=lambda item: (item[1], -ord(item[0])), reverse=True))
    # print(counted)
    for letter in counted:
        if i == 5: break
        i+=1
        ans += letter

    if ans == checksum:
        T += int(thing_to_add)
    # print(ans, checksum)

print(T)