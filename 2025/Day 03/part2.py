lines = [x for x in open('input.txt').read().split('\n')]
def get_max_digit(x, start_i, end_i):
    ind = start_i
    max_digit = 0
    for i in range(start_i, end_i):
        if (y:=int(x[i])) > max_digit:
            max_digit = y
            ind = i
    return max_digit, ind

DIGITS = 12
T = 0
for line in lines:
    num = ""
    max_i = -1
    for i in range(DIGITS):
        i_1, max_i = get_max_digit(line, max_i+1, len(line)-(DIGITS-1-i))
        num += str(i_1)
    T += int(num)
print(T)
