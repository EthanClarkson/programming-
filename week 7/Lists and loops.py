import random

characters = ["Rachel", "Monica", "Phoebe", "Joey", "Chandler", "Ross", "Gunther", "Janice"]

random.shuffle(characters)

sentence = ""
for i in range(0, len(characters)):
    if i == len(characters) - 1:
        sentence = f"{sentence}{characters[i]}."
    elif i == len(characters) - 2:
        sentence = f"{sentence}{characters[i]} and "
    else:
        sentence = f"{sentence}{characters[i]}, "

print(sentence)
