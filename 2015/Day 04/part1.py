import hashlib

a = open('input.txt').read()
i = 0
while str(hashlib.md5(str(a + str(i)).encode()).hexdigest())[:6] != "00000":
    i += 1

print(i)
