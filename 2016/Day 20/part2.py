expected_gifts = int(open('input.txt').read())
limit = expected_gifts // 10
sieve = [0] * limit

for elf in range(1, limit):
    sieve[elf:(elf * 50) + 1:elf] = [x + elf * 11 for x in sieve[elf:(elf * 50) + 1:elf]]

for house_num, presents in enumerate(sieve):
    if presents >= expected_gifts:
        print(house_num)
        break