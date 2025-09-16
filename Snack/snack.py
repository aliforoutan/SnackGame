from turtle import Turtle
import time
UP = 90
DOWN=270
LEFT=180
RIGHT=0
START_POSITION=[(0,0),(-20,0),(-40,0)]
class Snack:

    def __init__(self):
        self.segments=[]
        self.create()
        self.head=self.segments[0]
    
    def create(self):
        for position in START_POSITION:
            self.add_segment(position)


    def add_segment(self,position):
            new_segment=Turtle("square")
            new_segment.color("white")
            new_segment.penup()
            new_segment.goto(position)
            self.segments.append(new_segment)

    
    def move(self):
        for index in range(len(self.segments)-1 , 0, -1):
            new_x=self.segments[index-1].xcor()
            new_y=self.segments[index-1].ycor()
            self.segments[index].goto(new_x,new_y)
        self.segments[0].forward(20)
        
    

    def up(self):
        if self.head.heading() != DOWN:
            self.segments[0].setheading(UP)
            

    def down(self):
         if self.head.heading() != UP:
            self.segments[0].setheading(DOWN)
    

    def left(self):
         if self.head.heading() !=RIGHT:
            self.segments[0].setheading(LEFT)
    

    def right(self):
         if self.head.heading() != LEFT:
            self.segments[0].setheading(RIGHT)
    
