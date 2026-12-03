import time
start = time.time()
lines = [y for y in open("input.txt").read()]
mem = []
curr_file_id = 0
i = 0
for char in lines:
    if i % 2 == 1:
        for _ in range(int(char)):
            mem.append(".")
    else:
        for _ in range(int(char)):
            mem.append(curr_file_id)
        curr_file_id += 1
    i += 1
l,r = 0, len(mem)-1
while l<=r:
    while mem[l] != ".":
        l+=1
    while mem[r] == ".":
        r-=1
    mem[l],mem[r] = mem[r],mem[l]
mem[l],mem[r] = mem[r],mem[l]
i =0
T = 0
while type(mem[i]) == int:
    T += mem[i] * i
    i+=1
print(T)
end = time.time()
# print(end-start)