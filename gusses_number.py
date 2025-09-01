import random
import logo_art
EASY_LEVEL_ATTEMPTS=10
HARD_LEVEL_ATTEMPTS=5
def set_difficulty(level_chosen):
    if level_chosen=='easy':
        return EASY_LEVEL_ATTEMPTS
    else:
        return HARD_LEVEL_ATTEMPTS
def check_answer(guessed_number,answer,attempts):
    if guessed_number<answer:
        print("Your guess is too low")
        return attempts-1
    elif guessed_number>answer:
        print("Your guess is too high")
        return attempts-1
    else:
        print(f"Your guess is right...The answer was {answer}")

def game():
    print(logo_art.logo)
    print("Let me think of a number between 1 to 50.")
    answer=random.randint(1,50)
    level=input("Choose level of difficulty...Type 'easy' or 'hard': ")
    atttempts=set_difficulty(level)
    guessed_number=0
    while guessed_number!=answer:
        print(f"You have {atttempts} remaining to guesses the number.")
        guessed_number=int(input("Guesses a number: ")) 
        atttempts=check_answer(guessed_number,answer,atttempts)
        if atttempts==0:
            print("You are out of guesss.. You lose!")
            return
        elif guessed_number!=answer:
            print("Guess again")

game()