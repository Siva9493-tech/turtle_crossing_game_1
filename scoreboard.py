
from turtle import *

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level=0
        self.hideturtle()
        self.penup()
        self.level_up()


    def level_up(self):
        self.clear()
        self.setpos(-310, 260)
        self.write(f"Level:{self.level}",align="center",font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write("Game over", align="center", font=FONT)
