from turtle import Turtle
MOVE_DISTANCE = 20 #Constant
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
STARTING_LOCATION = ([0,0],[-20,0],[-40,0])
class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
    def create_snake(self):
        for position in STARTING_LOCATION:
            self.add_segment(position)

    def add_segment(self,position):
        segment = Turtle('square')
        segment.color('orange')
        segment.penup()
        segment.goto(position)
        self.segments.append(segment)

    def move(self):
        # every segment will follow the one before it
        for seg in range(len(self.segments) - 1, 0, -1):  # range(start, stop, step)
            new_x = self.segments[seg - 1].xcor()
            new_y = self.segments[seg - 1].ycor()
            self.segments[seg].goto(new_x, new_y)
        self.segments[0].forward(MOVE_DISTANCE)
    def extend(self):
        '''Add a new segment to snake'''
        self.add_segment(self.segments[-1].position())



    def Up(self):
        if self.head.heading() != DOWN:
            self.segments[0].setheading(90)
    def Down(self):
        if self.head.heading() != UP:
            self.segments[0].setheading(270)
    def Left(self):
        if self.head.heading() != RIGHT:
         self.segments[0].setheading(180)
    def Right(self):
        if self.head.heading() != LEFT:
         self.segments[0].setheading(0)