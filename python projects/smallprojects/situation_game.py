import turtle

wn=turtle.Screen()
wn.setup(width=600,height=600)
wn.bgcolor("black")
wn.title("game")


score=0

player=turtle.Turtle()
player.shape("turtle")
player.penup()
player.color("blue")
player.goto(0,-200)

zones= {
        
    "A": (-200, 200),
    "B": (-200, 100),
    "C": (-200, 0),
    "D": (-200, -100)

    }

# turtle to display questions
text=turtle.Turtle()
text.hideturtle()
text.penup()
text.goto(0,250)
text.color("white")

#feed back turtle
feedback=turtle.Turtle()
feedback.hideturtle()
feedback.penup()
feedback.goto(0,-200)

# turtle to display score
score_turtle=turtle.Turtle()
score_turtle.penup()
score_turtle.hideturtle()
score_turtle.goto(100,100)
score_turtle.color("green")
score_turtle.write("score: ",align="center",font=("Arial",14,"bold"))


def move_left():
    x=player.xcor()-40
    if x>-400:
        player.setx(x)

def move_right():
    x=player.xcor()+40
    if x<400:
        player.setx(x)
def move_up():
    y=player.ycor()+40
    if y<300:
        player.sety(y)
def move_down():
    y=player.ycor()-40
    if y>-300:
        player.sety(y)

wn.listen()         
wn.onkey(move_left,"Left")
wn.onkey(move_right,"Right")
wn.onkey(move_up,"Up")
wn.onkey(move_down,"Down")

# this creates specific sections for the computer to ask questions 
zone_turtle={}
for letter, pos in zones.items():
    zone = turtle.Turtle()
    zone.penup()
    zone.shape("square")
    zone.shapesize(stretch_wid=4, stretch_len=6)
    zone.color("green")
    zone.goto(pos)
    zone_turtle[letter] = zone

    # Draw label after zone so it appears on top, and center it in the zone
    label = turtle.Turtle()
    label.color("white")
    label.penup()
    label.hideturtle()
    label.goto(pos[0], pos[1])
    label.write(letter, align="center", font=("Arial", 16, "bold"))
   
   

questions = [
    ("What is the capital of France?", {"A": "Berlin", "B": "Paris", "C": "London", "D": "Rome"}, "B"),
    ("2 + 2 = ?", {"A": "3", "B": "5", "C": "4", "D": "6"}, "C"),
    ("Which planet is known as the Red Planet?", {"A": "Mars", "B": "Earth", "C": "Jupiter", "D": "Venus"}, "A"),
    ("who is known as the father of India", {"A": "GANDHI","B":"SARDAR PATEL","C":"bhagat singh","D":"br ambedkar"},"A")
]

question_index=0  
position_list=[]
# shows questions and options
def show_questions_options():
    global question_index,position_list
    question,options,answer=questions[question_index]
    text.clear()
    text.write(question,align="center", font=("Arial",14,"bold"))

    for option in position_list:
        option.clear()
    position_list.clear()


    for letter, position in zones.items():
        option_text=options.get(letter, " ")
        option=turtle.Turtle()
        option.penup()
        option.hideturtle()
        option.goto(position[0],position[1]-20)
        option.write(option_text, align="center", font=("Arial",10,"bold"))
        position_list.append(option)
def check_answer():
    global question_index, score
    for letter, zone in zones.items():
        if player.distance(zone)<50:
            if letter == questions[question_index][2]:
                feedback.clear()
                feedback.color("green")
                feedback.write("Correct!", align="center", font=("Arial", 14, "bold"))
                score += 1
            else:
                feedback.clear()
                feedback.color("red")
                feedback.write("Wrong! Correct answer: " + questions[question_index][2], align="center", font=("Arial", 14, "bold"))
            score_turtle.clear()
            score_turtle.write(f"Score: {score}", align="center", font=("Arial", 14, "bold"))
            question_index += 1 
            if question_index < len(questions):
                wn.ontimer(next_question(), 2000)
            else:
                wn.ontimer(end_game(),2000)

def next_question():
    global question_index
    feedback.clear()
    show_questions_options()
def end_game():
    global question_index
    wn.clear()
    feedback.clear()
    feedback.write("Game Over! Final Score: " + str(score), align="center", font=("Arial", 14, "bold"))
def select_zone():
    check_answer()
wn.listen()
wn.onkey(select_zone, "space")

show_questions_options()

wn.mainloop()

