import os,sys

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")
input_data = [x.replace("\"","") for x in sys.stdin.read().split(",")]

words_and_letters = {}
for word in input_data:
    temp = {}
    for letter in word:
        try:
            temp[letter] += 1
        except KeyError:
            temp[letter] = 1
    words_and_letters[word] = temp

all_names = list(words_and_letters.keys())
for a in range(len(all_names)):
    for b in range(a+1,len(all_names)):
        a_word = all_names[a]
        b_word = all_names[b]
        if words_and_letters[a_word] == words_and_letters[b_word]: print(f"{a_word}:{b_word}")

# GEMINI SOLUTION

import sys
import os

# 1. Setup I/O
if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")

def solve():
    # Read all words (split handles newlines/spaces)
    words = sys.stdin.read().split()

    # The "Buckets" Dictionary
    # Key:   The sorted string (Canonical Form)
    # Value: List of original words that match that key
    anagrams = {}

    # 2. THE O(N) LOOP
    # We visit each word exactly one time.
    for word in words:
        # Create the "Fingerprint"
        # sorted("DANGER") -> ['A', 'D', 'E', 'G', 'N', 'R']
        # "".join(...)     -> "ADEGNR"
        key = "".join(sorted(word))

        # Add to the correct bucket
        if key not in anagrams:
            anagrams[key] = []
        anagrams[key].append(word)

    # 3. Output
    # Iterate through the buckets we created
    for key in anagrams:
        group = anagrams[key]
        if len(group) >= 2:
            # Print the first two matches found
            print(f"{group[0]}: {group[1]}")

if __name__ == "__main__":
    solve()