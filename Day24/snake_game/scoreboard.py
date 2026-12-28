from turtle import Turtle
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data.txt"
ALIGNMENT = "center"
FONT = ("Courier", 20,"normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open("Day24/snake_game/data.txt") as data:
            self.high_score = int(data.read())
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.high_score :
            self.high_score = self.score
            with open(DATA_FILE,"w") as data :
                new_score = str(self.high_score)
                data.write(new_score) 
        self.score = 0
        self.update_scoreboard()

    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()
