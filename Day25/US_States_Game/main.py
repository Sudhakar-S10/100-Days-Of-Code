from turtle import Screen , Turtle
import pandas
screen = Screen()
turtle = Turtle()
screen.title("U.S States Game")
image = "Day25/US_States_Game/blank_states_img.gif"

screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("Day25/US_States_Game/50_states.csv")
all_states = data.state.to_list()

guessed_state = []
while len(guessed_state) < 50 :
    ans_state = screen.textinput(title= f"{len(guessed_state)}/50 States Correct", prompt="What's another state's ?")
    ans_state = ans_state.title()

    if ans_state == 'Exit' :
        missing_states = []
        for state in all_states :
            if state not in guessed_state :
                missing_states.append(state)
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("Day25/US_States_Game/states_to_learn.csv")
        break

    if ans_state in all_states :
        guessed_state.append(ans_state)
        t = Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == ans_state]
        t.goto(state_data.x.item(),state_data.y.item())
        t.write(ans_state)

