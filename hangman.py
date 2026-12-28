import random

words = ["apple","tiger","bala","singam"]

guessed = set()
attempts = 6

secret_word = random.choice(words)

display = ["_"] * len(secret_word)

print("Welcome to hangman!")
print("Word:", " ".join(display))


while "_" in display and attempts > 0:

    print("Word:"," ".join(display))
    print("attempts left:",attempts)

    guess = input("Guess a letter:").lower()

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.add(guess)

    if guess in secret_word:
        print("Correct guess!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

    else:
        print("Wrong guess!")
        attempts -= 1

if "_" not in display:
    print("you won!")
    print("Word:",secret_word)
else:
    print("you lose!")
    print("Secret word:",secret_word)