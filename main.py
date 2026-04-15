import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()
screen.setup(width=600, height=600)
screen.tracer(0)

screen.listen()
screen.onkey(player.move_up, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_car()
    car_manager.move_cars()

    #Detect collision the wall and reset
    if player.turtle.ycor() > 280:
        player.reset_position()
        car_manager.increase_speed()
        scoreboard.increase_level()

    #Detect collision all cars
    for car in car_manager.all_cars:
        if car.distance(player.turtle) < 20:
            game_is_on = False
            scoreboard.game_over()


screen.exitonclick()