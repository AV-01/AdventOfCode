lines = open('input.txt').read().split('\n')
dna = lines[-1]
instructions = {}
for i in lines[:lines.index('')]:
    val,key = i.split(" => ")[0],i.split(" => ")[1]
    # if instructions.get(key) is None:
    #     instructions[key] = []
    instructions[key] = val
total_moves = 0
import re
while dna != "e":
    # print(instructions)
    for key, val in instructions.items():
        total_moves += dna.count(key)
        dna = dna.replace(key,val)

print(total_moves)