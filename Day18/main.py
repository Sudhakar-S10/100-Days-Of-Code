from turtle import Turtle,Screen
import random
timmy = Turtle()
directions = [0,90,180,270]
screen = Screen()
screen.colormode(255)

def random_colour():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    return (r, g, b)

timmy.pensize(10)
timmy.speed("fastest")
for i in range(200):
    timmy.pencolor(random_colour())
    timmy.forward(30)
    timmy.setheading(random.choice(directions))



screen.exitonclick()

