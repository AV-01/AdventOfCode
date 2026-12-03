lines = [y for y in open("input.txt").read()]

files = []
spaces = []

file_id = 0
pos = 0

for i, char in enumerate(lines):
    count = int(char)
    if i % 2 == 0:
        files.append({'pos': pos, 'size': count, 'id': file_id})
        file_id += 1
    else:
        if count > 0:
            spaces.append({'pos': pos, 'size': count})
    pos += count

for file in reversed(files):
    for space in spaces:
        if space['pos'] >= file['pos']:
            break
        if space['size'] >= file['size']:
            file['pos'] = space['pos']

            space['size'] -= file['size']
            space['pos'] += file['size']
            break

total = 0
for file in files:
    for i in range(file['size']):
        total += file['id'] * (file['pos'] + i)

print(total)