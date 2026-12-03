import hashlib

a = open('input.txt').read()
i = 0
while str(hashlib.md5(str(a + str(i)).encode()).hexdigest())[:6] != "000000":
    i += 1
# Warning!!! This code will take a long time. You will start thinking:
# "huh, maybe this isn't the way... let's try to make another algo"
# STOP!!! Just wait like a minute. If it doesn't work, then leave it running while you code another solution.
# BUT LET THIS KEEP RUNNING! It'll get the answer!!
# - AV
print(i)
