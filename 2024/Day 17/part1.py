lines = open('input.txt').read().splitlines()
A = int(lines[0].split(": ")[1])
B = int(lines[1].split(": ")[1])
C = int(lines[2].split(": ")[1])
program = list(map(int,lines[4].split(": ")[1].split(",")))
i = 0
def get_combo_operand(operand):
    if operand < 4: return operand
    if operand == 4: return A
    if operand == 5: return B
    if operand == 6: return C

output = []
while i < len(program):
    opcode = program[i]
    operand = program[i+1]
    if opcode == 0: A = int(A/(2**get_combo_operand(operand)))
    if opcode == 1: B = B^operand
    if opcode == 2: B = get_combo_operand(operand)%8
    if opcode == 3 and A != 0:
        i = operand
        continue
    if opcode == 4: B = B ^ C
    if opcode == 5: output.append(get_combo_operand(operand)%8)
    if opcode == 6: B = int(A/(2**get_combo_operand(operand)))
    if opcode == 7: C = int(A/(2**get_combo_operand(operand)))
    i+=2

print(",".join(list(map(str,output))))