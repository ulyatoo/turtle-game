from turtle import *
class Sprite(Turtle):
    def __init__(self, x, y, step=10, shape='circle', color='black'):
        super().__init__()
        self.penup()
        self.speed(0)
        self.goto(x, y)
        self.step = step
        self.shape(shape)
        self.color(color)
    def move_up(self):
        self.goto(self.xcor(), self.ycor() + self.step)
    def move_down(self):
        self.goto(self.xcor(), self.ycor() - self.step)
    def move_right(self):
        self.goto(self.xcor() + self.step, self.ycor())
    def move_left(self):
        self.goto(self.xcor() - self.step, self.ycor())

    def is_collide(self, sprite):
        dist = self.distance(sprite.xcor(), sprite.ycor())
        if dist < 30:
            return True
        else:
            return False
    
    def set_move(self, x_start, y_start, x_end, y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end 
        self.y_end = y_end
        self.goto(x_start, y_start)
        self.setheading(self.towards(x_end, y_end))
    def make_step(self):
        self.forward(self.step)
        if self.distance(self.x_end, self.y_end) < self.step:
            self.set_move(self.x_end, self.y_end, self.x_start, self.y_start)

total_score = 0
player = Sprite(0, -100, 10, 'circle', 'orange')
left_bpl = Sprite(-200, 40, 10, 'square', 'red')
left_bpl.set_move(-200, 40, 200, 40)
right_bpl = Sprite(200, 100, 10, 'square', 'red')
right_bpl.set_move(200, 100, -200, 100)
end_pl = Sprite(0, 200, 0, 'triangle', 'green')

scr = player.getscreen()
scr.listen()

scr.onkey(player.move_up, 'Up')
scr.onkey(player.move_down, 'Down')
scr.onkey(player.move_right, 'Right')
scr.onkey(player.move_left, 'Left')

penup()
goto(150, 200)
pendown()
write('СЧЁТ:' + str(total_score), font =('Arial', 16, 'bold'))
while total_score < 3:
    left_bpl.make_step()
    right_bpl.make_step()
    if player.is_collide(end_pl):
        player.goto(0, -100)
        total_score += 1
        clear()
        write('СЧЁТ:' + str(total_score), font =('Arial', 16, 'bold'))
    if player.is_collide(right_bpl) or player.is_collide(left_bpl):
        end_pl.hideturtle()
        break
if total_score == 3:
    end_pl.write('ВЫ ПОБЕДИЛИ!', font=('Arial', 18, 'bold'))
else:
    end_pl.write('ВЫ ПРОИГРАЛИ!', font=('Arial', 18, 'bold'))

right_bpl.hideturtle()
left_bpl.hideturtle()
player.hideturtle()
