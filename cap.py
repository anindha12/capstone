import random

attempts_list = []

def show_score():
    if len(attempts_list) <= 0:
        print("There is currently no high score, it's yours for the taking!")
    else:
        print("The current high score is {} attempts".format(min(attempts_list)))

def start_game():
    random_number = int(random.randint(1, 100))
    print("Hello! Welcome to the number guessing game!")
    player_name = input("What is your name? ")
    wanna_play = input("Hi, {}, would you like to play the guessing game? (Enter Yes/No) ".format(player_name))
    attempts = 0
    show_score()
    
    while wanna_play.lower() == "yes":
        try:
            guess = input("Pick a number between 1 and 100: ")
            if int(guess) < 1 or int(guess) > 100:
                raise ValueError("Please guess a number within the given range")
            
            attempts += 1
            if int(guess) == random_number:
                print("Nice! You got it!")
                attempts_list.append(attempts)
                print("It took you {} attempts to guess the number!".format(attempts))
                show_score()
                play_again = input("Would you like to play again? (Enter Yes/No) ")
                if play_again.lower() == "yes":
                    attempts = 0
                    random_number = int(random.randint(1, 100))
                    continue
                else:
                    print("That's cool, have a great day!")
                    break
            elif int(guess) > random_number:
                print("It's too high")
            elif int(guess) < random_number:
                print("It's too low")
        
        except ValueError as error:
            print("Oh no! That is not a valid value. Try again...")
            print("({})".format(error))
if __name__ == "__main__":
    start_game()