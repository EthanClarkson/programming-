import random

number = random.choice(range(1, 101))

print("I am thinking of a number from 1 to 100. You have 5 guesses.")

won = False
game_over = False
guesses = 0

while game_over == False:
    need_input = True
    while need_input:
        try:
            guess = int(input(f"Guess {guesses + 1}: "))
            if guess < 1:
                print("Please enter a whole number from 1 to 100")
            elif guess > 100:
                print("Please enter a whole number from 1 to 100")
            else:
                need_input = False
        except ValueError:
            print("Please enter a whole number from 1 to 100")

    guesses = guesses + 1

    if guess == number:
        won = True
        game_over = True
    elif guess < number:
        print("Too low")
    else:
        print("Too high")

    if guesses == 5:
        game_over = True

if won:
    print(f"You win! The number was {number}. You got it in {guesses} guesses.")
else:
    print(f"You lose! The number was {number}.")
