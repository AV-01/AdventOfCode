from collections import Counter

lines = open('input.txt').read().splitlines()

T = 0
for line in lines:
    line = line.split()
    has_anagram = False
    for i in range(len(line)):
        for j in range(i+1, len(line)):
            if Counter(line[i]) == Counter(line[j]):
                has_anagram = True
    if not has_anagram:
        T += 1

print(T)