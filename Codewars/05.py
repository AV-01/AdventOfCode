with open("05.txt","r") as f:
    text = int(f.read().replace("\n",""))

sum = 0
for i in range(text+1):
    sum += i*i

print(sum)