lines = open('input.txt').read().splitlines()

alpha = 'abcdefghijklmnopqrstuvwxyz'

for line in lines:
    line = line.split('[')[0]
    original = line
    line = line.split('-')
    num = int(line[-1])
    line=line[:len(line)-1]
    ans = ''
    for word in line:
        for letter in word:
            curr_letter = alpha.index(letter)
            curr_letter += num
            curr_letter = curr_letter % 26
            ans += alpha[curr_letter]
        ans += ' '
    if ans == 'northpole object storage ':
        print(num)