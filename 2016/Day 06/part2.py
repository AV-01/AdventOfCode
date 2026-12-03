from collections import Counter

lines = open('input.txt').read().splitlines()

words = [[] for _ in range(len(lines[0]))]

for line in lines:
    for ind, letter in enumerate(line):
        words[ind].append(letter)

ans = ''

for word in words:
    counted = Counter(word)
    curr_letter = ''
    curr_count = float('inf')
    for letter, count in counted.items():
        if count < curr_count:
            curr_letter = letter
            curr_count = count
    ans += curr_letter

print(ans)