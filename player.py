from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("black")
        self.penup()
        self.goto(STARTING_POSITION)
        self.setheading(90)
        self.end_up()

    def move_up(self):
        new_y=self.ycor() + MOVE_DISTANCE
        self.sety(new_y)

    def end_up(self):
        return self.ycor()>FINISH_LINE_Y

    def starting_position(self):
        self.goto(STARTING_POSITION)



