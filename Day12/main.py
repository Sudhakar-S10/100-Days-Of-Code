import random
from art import logo



def hint(h_num) :
    if number + 5 < h_num :
        return "Too high"
    elif number - 5 > h_num :
        return "Too low"
    else:
        return "You're Near"

def rounds(x):
    if x == number:
        print("You Won ")
        return True
    else :
        hint_is = hint(x)
        print(hint_is)
        return False

run_again = True

while run_again != False :
    print("Welcome to Number Guessing Game")
    print(logo)
    count_max = 0
    number = random.randint(1, 100)
    level_choice = True

    while level_choice != False :

        choice = input("Choose Level Easy or Hard :").lower()
        if choice == "hard":
            print("You Have 5 Chances To Guess The Number Between 1 to 100")
            count_max = 5
            level_choice = False
        elif choice == "easy":
            print("You Have 10 Chances To Guess The Number Between 1 to 100")
            level_choice = False
            count_max = 10
        else :
            print("Please Enter a Valid Choice")

    count = 0
    won = False
    while count < count_max and won != True :
        guess = int(input("Guess the Number :"))
        won = rounds(guess)
        count += 1
        x = count_max - count
        if won :
            print(f"You have {x} More Chances To Guess The Number ")
        if not won :
            print("You Have Run Out of Guesses")


    print(f"The Correct Number is {number}\n")
    again = input("Do you want to play again ? Type (yes or no) :").lower()
    if again == "no":
        run_again = False
    else :
        print("\n"*20)

