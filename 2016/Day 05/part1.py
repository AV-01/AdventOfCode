import hashlib

door_id = open('input.txt').read().strip()
password = ""
index = 0

while len(password) < 8:
    test_str = door_id + str(index)
    hash_result = hashlib.md5(test_str.encode()).hexdigest()
    if hash_result.startswith("00000"):
        pos_char = hash_result[5]
        password += pos_char

    index += 1

print(password)