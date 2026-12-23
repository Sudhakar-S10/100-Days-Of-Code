from turtle import Turtle , Screen
tim = Turtle()
screen  = Screen()
def move_forward():
    tim.forward(10)

def move_backward():
    tim.backward(10)

def move_clock():
    tim.right(15)

def move_anti_clock():
    tim.left(15)

def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.penup()


screen.listen()

screen.onkeypress(key="w",fun=move_forward)  
screen.onkeypress(key="s",fun=move_backward) 
screen.onkeypress(key="d",fun=move_clock)  
screen.onkeypress(key="a",fun=move_anti_clock)   
screen.onkey(clear,"c")


screen.exitonclick()