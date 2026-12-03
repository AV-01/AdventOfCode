import hashlib

door_id = open('input.txt').read().strip()
password = ["_" for _ in range(8)]
found_chars = 0
index = 0

while found_chars < 8:
    test_str = door_id + str(index)
    hash_result = hashlib.md5(test_str.encode()).hexdigest()
    if hash_result.startswith("00000"):
        pos_char = hash_result[5]
        place_char = hash_result[6]
        if pos_char.isdigit() and (x:=int(pos_char)) < 8 and password[x] == '_':
            password[x] = place_char
            # uncomment this line for like... a sort of cinematic thing?
            # it's nice for showing progress ig
            print(''.join(password))
            found_chars += 1
    index += 1

print(''.join(password))