import time
import random
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
player=Player()
scoreboard=Scoreboard()


carManager = CarManager()
screen.setup(width=600, height=600)
screen.tracer(0)

screen.listen()
screen.onkey(player.up,"Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    carManager.create_car()
    carManager.move_cars()
    if player.ycor()>=player.FINISH_LINE_Y:
        player.reset_position()
        carManager.level_up()
        scoreboard.increase_level()
    for cars in carManager.all_cars:
        if cars.distance(player)<20:
            scoreboard.game_over()
            game_is_on=False

screen.exitonclick()

