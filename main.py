from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard

screen = Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.title('Snake Game')
screen.tracer(0) #Turning off the animation !! Must use update to refresh the screen


snake = Snake()
food = Food()
scoreboard = Scoreboard(0)

screen.listen()
screen.onkey(snake.Up,'Up')
screen.onkey(snake.Down,'Down')
screen.onkey(snake.Right, "Right")
screen.onkey(snake.Left, "Left")



game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1) # delay of 0.05 after every for
    snake.move()
    #Detecting the collision with food
    if snake.head.distance(food) <15:
        food.refresh()
        snake.extend()
        scoreboard.refresh()
    #Detect collision with walls
    if snake.head.xcor() > 290 or snake.head.xcor() <-290 or snake.head.ycor() >290 or snake.head.ycor() <-290:
        game_is_on = False
    #Detect collision w tail
    for body in snake.segments[1:]:
        if snake.head.distance(body) < 10:
         game_is_on = False
scoreboard.game_over()
screen.exitonclick()