lines = open('input.txt').read().splitlines()
A = 0
B = int(lines[1].split(": ")[1])
C = int(lines[2].split(": ")[1])
program = list(map(int,lines[4].split(": ")[1].split(",")))

def run_program(A_local, B_local, C_local, program_x):
    A_local = A_local
    B_local = B_local
    C_local = C_local
    def get_combo_operand(operand):
        if operand < 4: return operand
        if operand == 4: return A_local
        if operand == 5: return B_local
        if operand == 6: return C_local
    output = []
    i=0
    while i < len(program_x):
        opcode = program_x[i]
        operand = program_x[i + 1]
        if opcode == 0: A_local = int(A_local / (2 ** get_combo_operand(operand)))
        if opcode == 1: B_local = B_local ^ operand
        if opcode == 2: B_local = get_combo_operand(operand) % 8
        if opcode == 3 and A_local != 0:
            i = operand
            continue
        if opcode == 4: B_local = B_local ^ C_local
        if opcode == 5: output.append(get_combo_operand(operand)%8)
        if opcode == 6: B_local = int(A_local / (2 ** get_combo_operand(operand)))
        if opcode == 7: C_local = int(A_local / (2 ** get_combo_operand(operand)))
        i+=2
    return output

def find_a(current_a, depth):
    # Base case: If we found all numbers
    if depth == len(program):
        return current_a

    # We want to match the program from right-to-left
    # target_output = program[-(depth+1):]

    # Try the next 3 bits (0 through 7)
    for i in range(8):
        next_a = current_a * 8 + i

        # Run your EXISTING function
        output = run_program(next_a, 0, 0, program)

        # Check if the output matches the suffix we need so far
        if output == program[-(depth+1):]:
            result = find_a(next_a, depth + 1)
            if result is not None:
                return result

# Start search with a=0, depth=0
print(find_a(0, 0))
# print(",".join(list(map(str,output))))