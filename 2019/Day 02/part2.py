def solve():
    # Read input from file
    with open("input.txt", "r") as file:
        data = file.read().strip()
    
    # Convert string input to list of integers
    raw_data = [int(x) for x in data.split(",")]

    found = False
    for noun in range(100):
        if found: break
        for verb in range(100):
            # Create a fresh copy of the program for each iteration
            program = list(raw_data)
            
            # Set initial state
            program[1] = noun
            program[2] = verb

            index = 0
            while program[index] != 99:
                curr_op = program[index]
                pos1 = program[index + 1]
                pos2 = program[index + 2]
                target = program[index + 3]

                n1 = program[pos1]
                n2 = program[pos2]

                if curr_op == 1:
                    program[target] = n1 + n2
                elif curr_op == 2:
                    program[target] = n1 * n2
                
                index += 4
            
            if program[0] == 19690720:
                print(100 * noun + verb)
                found = True
                break

if __name__ == "__main__":
    solve()