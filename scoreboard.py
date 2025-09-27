from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self,score):
        super().__init__()
        self.highscore = 0
        self.color('white')
        self.penup()
        self.goto(0, 280)
        self.hideturtle()
        self.score = score
        self.write(f'Scoreboard: {self.score}',False,'center',('Arial',20,'normal'))
    def refresh(self):
        self.clear()
        self.score +=1
        self.write(f'Scoreboard: {self.score} High Score: {self.highscore}',False,'center',('Arial',20,'normal'))
    def reset(self):
        if self.highscore > self.score:
            self.highscore = self.score
        self.refresh()

    def game_over(self):
        self.goto(0, 0)
        self.write('Game Over.', False, 'center', ('Arial', 20, 'normal'))



