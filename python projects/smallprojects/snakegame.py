import turtle as t 
import random
import time

delay=0.1

# creating a screen 
wn=t.Screen()
wn.bgcolor("blue")
wn.tracer(0)
wn.title("SNAKE GAME")
wn.setup(width=600,height=600)
wn.tracer(0)
# snake head
sh=t.Turtle()
sh.shape("square")
sh.color("red")
sh.speed(0)
sh.penup()
sh.goto(0,0)
sh.direction="stop"
# food
f=t.Turtle()
f.color(random.choice(["red", "white",]))
f.shape(random.choice(["triangle", "circle", "square"]))
f.penup()
f.goto(0,100)

segments=[]
#score
sc=t.Turtle()
sc.speed(0)
sc.shape("square")
sc.color("white")
sc.penup()
sc.hideturtle()
sc.goto(0,270)
sc.write(" player score:0 , Highest score:0", align="center", font=("courier",20, "normal"))
#directions
def down():
    if sh.direction!="up":
        sh.direction="down"
def up():
    if sh.direction!="down":
        sh.direction="up"
def left():
    if sh.direction!="right":
        sh.direction="left"
def right():
    if sh.direction!="left":
        sh.direction="right"
# keybinding
wn.listen()
wn.onkeypress(down, "Down")
wn.onkeypress(up, "Up")
wn.onkeypress(left, "Left")
wn.onkeypress(right, "Right")

# movement
def move():
    if sh.direction=="up":
        sh.sety(sh.ycor()+20)

    if sh.direction=="down":
        sh.sety(sh.ycor()-20)

    if sh.direction=="left":
        sh.setx(sh.xcor()-20)

    if sh.direction=="right":
        sh.setx(sh.xcor()+20)
#snake eats food 
#food should move when snake eats it 
#score should update 
#if snake misses then food should move as function of time 
score=0
high_score=0
while True:
    wn.update()
    
    if sh.xcor()>290 or sh.xcor()<-290 or sh.ycor()>290 or sh.ycor()<-290:
        time.sleep(1)
        sh.goto(0,0)
        sh.direction = "stop"

        # clear the segments 
        for i in segments:
            i.goto(1000,1000)
        segments.clear()
        f.goto(0,100)
        sc.clear()
        score=0
        sc.write(f" player score : {score} , Highest score : {high_score}", align="center", font=("courier",20, "normal"))

    
    
    
    if sh.distance(f)<20:
        #move food to a random spot on the screen 
        # this means food has collided with the snake 
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        f.goto(x,y)

        new_segment=t.Turtle()
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.speed(0)
        new_segment.penup()
        segments.append(new_segment)
        score+=10
        if score>high_score:
            high_score=score
        sc.clear()
        sc.write(f"player score:{score}, highest score{high_score}", align="center", font=("courier",20,"normal") )

    for index in range (len(segments)-1,0,-1):
            x=segments[index-1].xcor()
            y=segments[index-1].ycor()
            segments[index].goto(x,y)


    if len(segments)>0:
            x=sh.xcor()
            y=sh.ycor()
            segments[0].goto(x,y)
    
    move()
    
    
    for segment in segments:
        if segment.distance(sh)<20:
            time.sleep(1)
            sh.goto(0,0)
            sh.direction="stop"
            for i in segments:
                i.goto(1000,100)
            segments.clear()
            sc.clear()
            score=0
            sc.write(f"player score:{score}, highest score{high_score}", align="center", font=("courier",20,"normal") )
            
            
    
    time.sleep(delay)
            








    




