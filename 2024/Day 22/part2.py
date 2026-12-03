import sys, os
if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")
lines = list(map(int,sys.stdin.read().split()))

def mix(a,b): return a^b
def prune(a): return a%16777216

t=0
for line in lines:
    curr = line
    for _ in range(2000):
        # step 1
        curr = prune(mix(curr, curr*64))
        # step 2
        curr = prune(mix(curr,curr//32))
        # step 3
        curr = prune(mix(curr,curr*2048))
        last_digit = curr % 10
    t+=curr

print(t)