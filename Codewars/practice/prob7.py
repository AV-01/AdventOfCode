import os,sys

if os.path.exists("input.txt"):
    sys.stdin = open("input.txt", "r")
lines = sys.stdin.read().splitlines()

skill_i = lines.index("[Skills]")
goals_i = lines.index("[Goals]")
end_i = lines.index("[End]")

skill_prereqs = {}
# skill_prereqs = {x.split(": ")[0] : x.split(": ")[1].split(", ")for x in lines[skill_i+1:goals_i]}
# print(lines)
for x in lines[skill_i+1:goals_i]:
    split_x = x.split(": ")
    try:
        skill_prereqs[split_x[0]] = split_x[1].split(", ")
    except IndexError:
        try:
            skill_prereqs[split_x[0]] = split_x[1]
        except IndexError:
            skill_prereqs[split_x[0]] = []

goals_list = {x.split(": ")[0] : x.split(": ")[1].split(", ") for x in lines[goals_i+1:end_i]}
def get_all_prereqs(goal):
    to_learn = [goal]
    to_return = []
    while to_learn:
        curr_skill = to_learn.pop(0)
        if curr_skill in to_return: continue
        for i in skill_prereqs[curr_skill]:
            to_learn.append(i)
        to_return.append(curr_skill)
    return to_return

for name, goals in goals_list.items():
    # print(name,goals)
    curr_prereqs = []
    for g in goals:
        for q in get_all_prereqs(g)[::-1]:
            if not q in curr_prereqs: curr_prereqs.append(q)
        # curr_prereqs.extend(get_all_prereqs(g)[::-1])
    print(f"{name}: ",end="")
    for p in curr_prereqs:
        print(f"{p} ", end="")
    print()