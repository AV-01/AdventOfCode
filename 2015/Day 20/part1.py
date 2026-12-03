expected_gifts = int(open('input.txt').read())
limit = expected_gifts // 10
sieve = [0] * limit

for elf in range(1, limit):
    for house in range(elf, limit, elf):
        sieve[house] += elf * 10

for house_num, presents in enumerate(sieve):
    if presents >= expected_gifts:
        print(house_num)
        break
