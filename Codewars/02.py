with open("02.txt","r") as f:
    text = f.read().split()
    text = [int(x) for x in text]
print(text[0] * text[1])