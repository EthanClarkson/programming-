import random
letters = "abcdefghijklmnopqrstuvwxyz"
input_letter = random.choice(letters)

# don't edit the code above
# put your code below here:

print(input_letter)

if input_letter == "a" or input_letter == "e" or input_letter == "i" or input_letter == "o" or input_letter == "u":
    output = "vowel"
elif input_letter == "y":
    output = "it depends"
else:
    output = "consonant"

print(output)

