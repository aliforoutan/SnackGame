from turtle import Turtle,Screen
import time
from scoreboard import ScoreBoard
from food import Food
from snack import Snack


screen=Screen()
screen.bgcolor("black")
screen.title("Snack Game")
screen.setup(width=600,height=600)
screen.tracer(0)


snack=Snack()
food=Food()
scoreboard=ScoreBoard()


screen.listen()
screen.onkey(snack.up,"Up")
screen.onkey(snack.down,"Down")
screen.onkey(snack.left,"Left")
screen.onkey(snack.right,"Right")

game_continue=True

while game_continue:
    screen.update()
    time.sleep(0.1)
    snack.move()

    #Detect Collision
    if snack.head.distance(food) < 15:
        scoreboard.increase()    
        food.refrresh()
        snack.add_segment(snack.segments[-1].position())
     
    #Detect collision with Wall
    if snack.head.xcor() >285 or snack.head.xcor() < -285 or snack.head.ycor() >285 or snack.head.ycor() < -285:
        game_continue=False
        scoreboard.game_over()
    
    #Detect collision with body
    for seg in snack.segments:
        if snack.head != seg:
            if snack.head.distance(seg) < 10:
                game_continue=False
                scoreboard.game_over()


screen.exitonclick()