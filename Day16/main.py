from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

is_on = True
while is_on:
    query = input(f"What would you like? {menu.get_items()}: ").lower()
    if query == "off":
        is_on = False
    elif query == "report":
        coffee_maker.report()
        money_machine.report()
    else :
        drink = menu.find_drink(query)
        if drink is not None:
            x=coffee_maker.is_resource_sufficient(drink)
            if x is True :
                cost = drink.cost
                print(f"You Need To Pay ${cost}")
                payment_successful = money_machine.make_payment(cost)
                if payment_successful:
                    coffee_maker.make_coffee(drink)
                    

