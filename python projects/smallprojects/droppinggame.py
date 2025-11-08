import turtle
import random 
import time
import winsound# to create sound effects
from playsound import playsound# to play sound effects

# create a screen 
wn=turtle.Screen()
wn.setup(width=600,height=600)
wn.bgcolor("black")
wn.title("dropping coins")
wn.tracer(0)
# create a turtle for the basket  
basket=turtle.Turtle()
basket.shape("square")
basket.shapesize(stretch_wid=2, stretch_len=2)
basket.color("red")
basket.penup()
basket.speed(0)
basket.goto(0,-280)
# creating score
score=turtle.Turtle()
score.speed(0)
score.goto(0,280)
score.color("white")
score.penup()
score.hideturtle()
score.write("Score: 0", align="center", font=("Courier", 16, "bold"))
# create turtle for the coins 
coin=turtle.Turtle()
coin.shape("circle")
coin.color("yellow")
coin.penup()
coin.speed(0)

# set falling down of coins 
def drop_coin():
    coin.goto(random.randint(-300,300),280)

# movement
def left():
    x=basket.xcor()
    if x>-280:
        x-=15
        basket.setx(x)
def right():
    x=basket.xcor()
    if x<280:
        x+=15
        basket.setx(x)
# keyboard bindings
wn.listen()
wn.onkeypress(right, "Right")
wn.onkeypress(left, "Left")

point=0

# main loop
while True:
    wn.update()
    y=coin.ycor()
    y-=20
    coin.sety(y)
    time.sleep(0.1)

    # collision check with basket 
    if coin.distance(basket)<20:
        drop_coin()
        point+=1
        playsound("C:\\Users\\hp\\OneDrive\\Desktop\\vivaan heritage\\python projects\\ball.bounce.mp3", block=False)
        score.clear()
        score.write(f"Score: {point}", align="center", font=("Courier", 16, "bold"))

    # if coin goes out of bounds 
    if coin.ycor()<-280:
        time.sleep(1)
        drop_coin()
        point-=1
        score.clear()
        score.write(f"Score: {point}", align="center", font=("Courier", 16, "bold"))

    # end 


    if point==5:
        time.sleep(1)
        score.clear()
        score.goto(0,0)
        basket.hideturtle()
        coin.hideturtle()
        score.write(f"Score: {point} game over ", align="center", font=("Courier", 30, "bold"))
    



    
    










 





