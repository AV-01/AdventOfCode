lines = open('input.txt').read().splitlines()
register = {}
def get_val(letter):
    if letter in register:
        return register.get(letter, 0)
    else:
        register[letter] = 0
        return register.get(letter, 0)
def check_cond(line):
    experession = ''.join(line[4:])
    val = get_val(line[4])
    return eval(experession.replace(line[4], str(val)))

def exec_command(line):
    if not line[0] in register:
        register[line[0]] = 0

    if line[1] == 'inc':
        register[line[0]] += int(line[2])

    elif line[1] == 'dec':
        register[line[0]] -= int(line[2])

    else:
        print('unknown: ' + line[1])
for line in lines:
    line = line.split()
    if check_cond(line):
        exec_command(line)

print(max(register.values()))