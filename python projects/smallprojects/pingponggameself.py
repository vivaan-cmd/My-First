import turtle 
import winsound
#making a screen and assigning its bg color, dimensions and title
wn=turtle.Screen()
wn.title("Ping Pong Game by Vivaan Gupta")
wn.bgcolor("black")
wn.setup(width=800 , height=600)
wn.tracer(0)
# paddle a 
paddle_a=turtle.Turtle()
paddle_a.shape("square")
paddle_a.speed(0)
paddle_a.color("white")
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.penup()
paddle_a.goto(-350,0)
# paddle b
paddle_b= turtle.Turtle()
paddle_b.shape("square")
paddle_b.speed(0)
paddle_b.color("white")
paddle_b.shapesize(stretch_wid=5,stretch_len=1)
paddle_b.penup()
paddle_b.goto(350,0)

# ball 
ball=turtle.Turtle()
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0,0)
ball.dx=0.2
ball.dy=0.2
# pen
pen=turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("Player A : 0 , Player B : 0", align="center", font=("courier",23,"italic"))


# function for movement of paddle a 
def paddle_a_up():
    y=paddle_a.ycor()
    if y+50<290:
        y+=20
        paddle_a.sety(y)
def paddle_a_down():
    y=paddle_a.ycor()
    if y-50>-290:
        y-=20
        paddle_a.sety(y)
def paddle_b_up():
    y=paddle_b.ycor()
    if y+50<290:
        y+=20
        paddle_b.sety(y)
def paddle_b_down():
    y=paddle_b.ycor()
    if y-50>-290:
        y-=20
        paddle_b.sety(y)

# keybindings
wn.listen()
wn.onkeypress(paddle_a_up, "w")
wn.onkeypress(paddle_a_down, "s")
wn.onkeypress(paddle_b_up,"Up")
wn.onkeypress(paddle_b_down,"Down")

score_a=0
score_b=0

# main loop 
while True:
    
    wn.update()
    #movement of the ball on the screen 
    
    ball.sety(ball.ycor()+ ball.dy)
    ball.setx(ball.xcor()+ ball.dx)
    # top and bottom border 
    if ball.ycor()>290:
        ball.sety(290)
        ball.dy*=-1
        winsound.PlaySound("ball.bounce.mp3", winsound.SND_ASYNC)
    if ball.ycor()<-290:
        ball.sety(-290)
        ball.dy*=-1
        winsound.PlaySound("ball.bounce.mp3", winsound.SND_ASYNC)
    # left and right borders 
    if ball.xcor()>390:
        ball.goto(0,0)
        ball.dx*=-1
        score_b+=1
        pen.clear()
        pen.write(f"Player A : {score_a} , Player B : {score_b}", align="center", font=("courier",23,"italic"))

    if ball.xcor()<-390:
        ball.goto(0,0)
        ball.dx*= -1
        score_a+=1
        pen.clear()
        pen.write(f"Player A : {score_a} , Player B : {score_b}", align="center", font=("courier",23,"italic"))
    
    if ball.xcor()>340 and ball.xcor()< 350 and ball.ycor()<paddle_b.ycor()+50 and ball.ycor()>paddle_b.ycor()-50:
        ball.setx(340)
        winsound.PlaySound("ball.bounce.mp3", winsound.SND_ASYNC)
        ball.dx*=-1
    if ball.xcor()>-350 and ball.xcor()< -340 and ball.ycor()<paddle_a.ycor()+50 and ball.ycor()>paddle_a.ycor()-50:
        ball.setx(-340)
        winsound.PlaySound("ball.bounce.mp3", winsound.SND_ASYNC)
        ball.dx *= -1
    


    
