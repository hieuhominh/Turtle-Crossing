from turtle import Screen, Turtle
STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player:
    def __init__(self):
        self.turtle = Turtle()
        self.turtle.shape("turtle")
        self.turtle.color("blue")
        self.turtle.setheading(90)
        self.turtle.penup()
        self.turtle.goto(STARTING_POSITION)

    def move_up(self):
        new_y = self.turtle.ycor() + MOVE_DISTANCE
        self.turtle.sety(new_y)

    def reset_position(self):
        self.turtle.goto(STARTING_POSITION)