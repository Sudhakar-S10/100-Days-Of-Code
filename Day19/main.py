from turtle import Turtle , Screen
import random

screen  = Screen()
screen.setup(width=500,height=400)
user_bet = screen.textinput(title="Make your Bet",prompt="Which turtle will win the race? Enter a Colour: ")

red = Turtle('turtle')
orange = Turtle('turtle')
yellow = Turtle('turtle')
green = Turtle('turtle')
blue = Turtle('turtle')
purple = Turtle('turtle')

turtles = [red,orange,yellow,green,blue,purple]
colors = ["red","orange","yellow","green","blue","purple"]

x=-230
y=-100
for t_index in range(0,6):
    t_name = turtles[t_index]
    t_name.color(colors[t_index])
    t_name.penup()
    t_name.goto(x,y)
    y += 30
    
is_race_on = False

if user_bet :
    is_race_on = True

while is_race_on:
    for turtle in turtles:
        if turtle.xcor() > 210:
            is_race_on = False 
            winning_turtle = turtle.pencolor()

            if winning_turtle == user_bet :
                print(f"You Won ! {winning_turtle} turtle is winner")
            else :
                print(f"You Lost ! {winning_turtle} turtle is winner")

        rand_dist = random.randint(0,10)
        turtle.forward(rand_dist)


screen.clearscreen()
writer = Turtle()
writer.color(winning_turtle)
if winning_turtle == user_bet :
    result = "YOU WON !"+ "\n" + winning_turtle.title() + " is the winner"
else : 
    result = "YOU LOST !"+ "\n" + winning_turtle.title() + " is the winner"

writer.hideturtle()
writer.write(result, align="center", font=("Verdana", 16, "bold"))


screen.exitonclick()