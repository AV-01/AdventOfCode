data = open('input.txt').read()

nums = []
temp = ""
for i in range(len(data)):
    if data[i] == "-" or data[i].isdigit():
        temp += data[i]
    elif data[i-1].isdigit():
        nums.append(int(temp))
        temp = ""
    else:
        continue
try:
    nums.append(int(temp))
except ValueError as e:
    pass
print(sum(nums))