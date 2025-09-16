from turtle import Turtle
class ScoreBoard(Turtle):

    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0,275)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score : {self.score} ", align="center", font=("Arial",12 ))
    
    def increase(self):
        self.score += 1
        self.update_score()

    def game_over(self):
        self.goto(0,0)
        self.write(f"Game Over ", align="center", font=("Arial",12 ))