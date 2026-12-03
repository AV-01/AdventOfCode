import sys,os

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")

import itertools
lines = [x.split() for x in sys.stdin.read().splitlines()]
for line in lines:
    if line[0] == "0": break
    target_word = line[1]
    recycled_words = line[2:]
    # substring the target word, and see if that part is in any two other words
    found = False
    for split_point in range(1,len(target_word)):
        part1,part2 = target_word[:split_point], target_word[split_point:]
        for word1,word2 in itertools.permutations(recycled_words, r=2):
            if found==False and part1 in word1 and part2 in word2:
                print(target_word, word1,word2)
                found = True
                break
            if found == True: break