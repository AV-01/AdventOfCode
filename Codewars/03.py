with open("03.txt", "r") as f:
    t = f.read().split("\n")

def check_prime(num):
    if num == 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

for x in t[0:len(t)-1]:
    magnanimous = True
    for index in range(1,len(x)):
        if not check_prime(int(x[0:index]) + int(x[index:])):
            magnanimous = False
    if magnanimous:
        print(f"{x} MAGNANIMOUS")
    else:
        print(f"{x} PETTY")