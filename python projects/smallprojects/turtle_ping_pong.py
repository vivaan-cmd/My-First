import turtle 

win = turtle.Screen()
win.bgcolor("black")
win.title("Turtle Arcade Base")
win.setup(width=600, height=600)

# Create paddle
paddle = turtle.Turtle()
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_wid=1, stretch_len=5)
paddle.penup()
paddle.goto(0, -250)
# create ball 
ball= turtle.Turtle()
ball.shape("triangle")
ball.color("purple")
ball.penup()
ball.goto(0,0)
ball.dx=4
ball.dy=4
# paddle move right
def paddle_right():
    x = paddle.xcor()
    if x < 250:
        paddle.setx(x + 20)
# paddle move left
def paddle_left():
    x= paddle.xcor()
    if x > -250:
        paddle.setx(x-20)
# key bindings
win.listen()
win.onkey(paddle_right, "Right") 
win.onkey(paddle_left, "Left")
# main loop
while True:
    ball.setx(ball.xcor()+ ball.dx)
    ball.sety(ball.ycor()+ ball.dy)
    #bounce back from top screen
    if ball.ycor()>290:
        ball.sety(290)
        ball.dy*=-1
    # bounce back from left and right screen
    if ball.xcor()>290 or ball.xcor()< -290:
        ball.dx*=-1
    #bounce on paddle 
    if (ball.ycor() < -240 and ball.ycor() > -250) and \
       (paddle.xcor() - 50 < ball.xcor() < paddle.xcor() + 50):
        ball.sety(-240)
        ball.dy*=-1
    # bounce from bottom screen 
    if ball.ycor()< -290:
        ball.goto(0,0) 
        ball.dy*=-1





