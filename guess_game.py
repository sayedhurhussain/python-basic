# Gues s the number game
import random

def play_game():

    lucky_num = random.randint(1, 100)

    while True:
        user_num = int(input("Guess the lucky number: "))
        
        if user_num == lucky_num:
            print("You won the game!")
            break
        elif user_num > lucky_num:
            print("Too high! Try again.")
        else:
            print("Too low! Try again.")

    print("Thanks for playing!")

print(play_game())