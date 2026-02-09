import turtle
import time
import random
delay = 0.1
score = 0
high_score = 0

wn = turtle.Screen()
wn.title('Snake Game')
wn.setup(width = 600 , height = 600)
wn.bgcolor('Grey')

grid = turtle.Turtle()
grid.pu()
grid.speed('fastest')
grid.color('white')
for i in range(-240 , 260 , 20):
    grid.pu()
    grid.goto(-240 , i)
    grid.pd()
    grid.goto(240,i)

for i in range(-240 , 260 , 20):
    grid.pu()
    grid.goto(i , -240)
    grid.pd()
    grid.goto(i,240)
grid.ht()

head = turtle.Turtle()
head.speed(4)

head.shape('triangle')
head.color('purple')
head.direction = 'stop'
head.pu()

food = turtle.Turtle()
food.pu()
food.color('yellow')
food.shape('circle')
food.setpos(100 , 100)
food.speed('fastest')




def go_up():
    if head.direction != 'down':
        head.direction = 'up'
        head.setheading(90)
def go_left():
    if head.direction != 'right':
        head.direction = 'left'
        head.setheading(180)
def go_down():
    if head.direction != 'up':
        head.direction = 'down'
        head.setheading(270)
def go_right():
    if head.direction != 'left':
        head.direction = 'right'
        head.setheading(0)

def move():
    if head.direction == 'up':
        y = head.ycor()
        head.sety(y+20)
    if head.direction == 'down':
        y = head.ycor()
        head.sety(y-20)
    if head.direction == 'left':
        x = head.xcor()
        head.setx(x-20)
    if head.direction == 'right':
        x = head.xcor()
        head.setx(x+20)


wn.listen()
wn.tracer(0)
wn.onkeypress(go_up , 'w')
wn.onkeypress(go_up , 'Up')
wn.onkeypress(go_down , 's')
wn.onkeypress(go_down , 'Down')
wn.onkeypress(go_left , 'a')
wn.onkeypress(go_left , 'Left')
wn.onkeypress(go_right , 'Right')
wn.onkeypress(go_right , 'd')

segments = []

while(True):
    move()
    wn.update()
    if(head.distance(food) < 20):
        x = random.randint(-240 , 240)
        y = random.randint(-240,240)
        food.setpos(x,y)

        new_segment = turtle.Turtle()
        new_segment.color('pink')
        new_segment.speed('fastest')
        new_segment.shape('square')
        new_segment.pu()
        segments.append(new_segment)
        
        
        
    if(head.xcor() > 220):
        head.setx(-220)
    if(head.xcor() < -220):
        head.setx(220)
    if(head.ycor() > 220):
        head.sety(-220)
    if(head.ycor() < -220):
        head.sety(220)

    for i in segments:
        if(head.distance(i) < 20):
            for i in segments:
                i.goto(1000,1000)
            segments.clear()
            delay = 0.1
    time.sleep(delay)

    for s in range(len(segments)-1 , 0 , -1):
        x = segments[s-1].xcor()
        y = segments[s-1].ycor()
        segments[s].goto(x,y)

    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)

wn.mainloop()

  




