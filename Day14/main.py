from game_data import data
from art import logo,vs
import random

def random_data():
    return random.choice(data)

def string_print(dict_data):
    string1 = dict_data["name"] + ", " + dict_data["description"] + ", " + dict_data["country"]
    return string1

def compare(data1, data2, a_or_b):
    if a_or_b == "a":
        if data1["follower_count"] > data2["follower_count"]:
            return True
        else:
            return False
    else:
        if data2["follower_count"] > data1["follower_count"]:
            return True
        else:
            return  False

option1 = random_data()
score = 0

correct_ans = True
while correct_ans:
    print("\n" * 20)
    print(logo)
    if score != 0 :
        print(f"You're right! Current score {score}.")

    print(f"Compare A : {string_print(option1)}")
    print(vs)
    option2 = random_data()
    while option1 == option2:
        option2 = random_data()

    print(f"Against B : {string_print(option2)}")
    guess = ""
    while guess not in ["a","b"]:
        guess = input("Who has more followers? Type 'A' or 'B':").lower()

    compare_ans = compare(option1, option2, guess)
    if compare_ans == True:
        option1 = option2
        correct_ans = True
        score += 1
    else:
        correct_ans = False
        print("\n" * 20)
        print(logo)
        print(f"Sorry, that's wrong. Final score: {score}")
