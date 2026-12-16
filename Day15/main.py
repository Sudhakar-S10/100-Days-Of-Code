from menu_data import MENU,resources

def check_resources(drink):
    if drink == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${resources['money']}")
        return False
    else :
        for i in MENU:
            if drink == i:
                if resources["water"] < MENU[drink]["ingredients"]["water"]:
                    print("Sorry there is not enough water.")
                    return False
                elif resources["coffee"] < MENU[drink]["ingredients"]["coffee"]:
                    print("Sorry there is not enough coffee.")
                    return False
                elif drink != "espresso" and resources["milk"] < MENU[drink]["ingredients"]["milk"]:
                            print("Sorry there is not enough milk.")
                            return False
                else :            
                    print("You Need To Pay $",MENU[drink]["cost"])
                    return True

def process_coins(drink):
    print("Please insert coins.")
    total = int(input("How many quarters?: ")) * 0.25
    total += int(input("How many dimes?: ")) * 0.10
    total += int(input("How many nickels?: ")) * 0.05
    total += int(input("How many pennies?: ")) * 0.01
    if total == MENU[drink]["cost"]:
        resources["money"] += total
        return True
    elif total < MENU[drink]["cost"]:
        print("\nSorry that's not enough money. Money refunded.\n")
        return False
    else:
        change = round(total - MENU[drink]["cost"],2)
        if change > resources["money"]:
            print("\nSorry we don't have enough change. Money refunded.\n")
            return False
        else:
            resources["money"] += total
            resources["money"] -= change
            print(f"\nHere is ${change} in change.\n")
            return True

turn_off = True
while turn_off != False:
    query = ""     
    while query not in ["espresso","latte","cappuccino","report"]:   
        print("\n"*40)
        query = input("What would you like? (espresso/latte/cappuccino): ").lower()

    ingredient_available = check_resources(query)

    if ingredient_available:
        payment = False
        while payment != True:
            payment = process_coins(query)
            if payment == False:
                try_again = input("\nDo you want to try again? (yes/no): ").lower()
                if try_again == "no":
                    break
        
        if payment == True:
            resources["water"] -= MENU[query]["ingredients"]["water"]
            resources["coffee"] -= MENU[query]["ingredients"]["coffee"]
            if query != "espresso":
                resources["milk"] -= MENU[query]["ingredients"]["milk"]

            print(f"\nHere is your {query}. Enjoy!")
    
            

    ans = ""
    while ans not in ["yes","no","y","n"]:
        ans = input("\nDo you want to Turn Off the Coffee Machine? (yes/no): ").lower()
    if ans == "yes":
        turn_off = False