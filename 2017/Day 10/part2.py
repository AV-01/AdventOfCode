password = open('input.txt').read()
alphabet = "abcdefghijklmnopqrstuvwxyz"


def increment(a):
    x = [y for y in a]
    for i in range(len(x) - 1, -1, -1):
        if x[i] != "z":
            x[i] = alphabet[alphabet.index(x[i]) + 1]
            break
        x[i] = "a"
    return "".join(x)


def check_validity(a):
    if "o" in a or "l" in a or "i" in a:
        return False
    double_count = 0
    i = 0
    while i < len(a) - 1:
        if a[i] == a[i + 1]:
            double_count += 1
            i += 1
        i += 1
    has_run = False
    for i in range(len(a) - 2):
        if alphabet.index(a[i]) + 2 == alphabet.index(a[i + 1]) + 1 == alphabet.index(a[i + 2]):
            has_run = True
            break
    return double_count >= 2 and has_run


while not check_validity(password):
    password = increment(password)

password = increment(password)

while not check_validity(password):
    password = increment(password)

print(password)
