import turtle

# Screen setup
win = turtle.Screen()
win.bgcolor("black")
win.title("Multiple Choice Turtle Quiz")
win.setup(width=600, height=600)

# Player setup
player = turtle.Turtle()
player.color("white")
player.shape("turtle")
player.penup()
player.goto(-250, 0)

# Score
score = 0

# Zones (A/B/C/D)
zones = {
    "A": (-200, 200),
    "B": (-200, 100),
    "C": (-200, 0),
    "D": (-200, -100)
}

# Draw zones
for letter, pos in zones.items():
    zone = turtle.Turtle()
    zone.shape("square")
    zone.shapesize(stretch_wid=4, stretch_len=6)
    zone.color("blue")
    zone.penup()
    zone.goto(pos)

    # Label zones
    label = turtle.Turtle()
    label.color("white")
    label.penup()
    label.hideturtle()
    label.goto(pos[0], pos[1] - 40)
    label.write(letter, align="center", font=("Arial", 14, "bold"))

# Text turtle for questions
text = turtle.Turtle()
text.color("white")
text.penup()
text.hideturtle()
text.goto(0, 230)

# Feedback turtle
feedback = turtle.Turtle()
feedback.color("yellow")
feedback.penup()
feedback.hideturtle()
feedback.goto(0, -230)

# Score display turtle
score_display = turtle.Turtle()
score_display.color("green")
score_display.penup()
score_display.hideturtle()
score_display.goto(200, 250)
score_display.write("Score: 0", align="center", font=("Arial", 14, "bold"))

# Question list: (question, options dict, correct letter)
questions = [
    ("What is the capital of France?", {"A": "Berlin", "B": "Paris", "C": "London", "D": "Rome"}, "B"),
    ("2 + 2 = ?", {"A": "3", "B": "5", "C": "4", "D": "6"}, "C"),
    ("Which planet is known as the Red Planet?", {"A": "Mars", "B": "Earth", "C": "Jupiter", "D": "Venus"}, "A")
]

question_index = 0
option_labels=[]

# Display question and options
def show_question():
    global question_index
    question, options, _ = questions[question_index]
    text.clear()
    text.write(question, align="center", font=("Arial", 16, "bold"))

    for label in option_labels:
        label.clear()

    for letter, pos in zones.items():
        # Show option text below the zone
        opt = options.get(letter, "")
        label = turtle.Turtle()
        label.color("white")
        label.penup()
        label.hideturtle()
        label.goto(pos[0], pos[1] + 20)
        label.write(opt, align="center", font=("Arial", 12, "normal"))
        option_labels.append(label)

# Check answer
def check_answer():
    global score, question_index

    y = player.ycor()
    selected = None
    for letter, pos in zones.items():
        if abs(y - pos[1]) < 40:
            selected = letter
            break

    if not selected:
        return  # No selection

    _, _, correct = questions[question_index]

    if selected == correct:
        feedback.clear()
        feedback.write("Correct!", align="center", font=("Arial", 14, "bold"))
        score += 1
    else:
        feedback.clear()
        feedback.write(f"Wrong! Answer: {correct}", align="center", font=("Arial", 14, "bold"))

    score_display.clear()
    score_display.write(f"Score: {score}", align="center", font=("Arial", 14, "bold"))

    question_index += 1
    if question_index < len(questions):
        win.ontimer(next_question, 2000)
    else:
        win.ontimer(end_game, 2000)

def next_question():
    feedback.clear()
    player.goto(-250, 0)
    show_question()

def end_game():
    text.clear()
    feedback.clear()
    text.goto(0, 0)
    text.write(f"Quiz Over! Final Score: {score}", align="center", font=("Arial", 18, "bold"))

# Movement functions
def move_up():
    y = player.ycor() + 40
    if y <= 300:
        player.sety(y)

def move_down():
    y = player.ycor() - 40
    if y >= -300:
        player.sety(y)

def submit():
    check_answer()

# Key bindings
win.listen()
win.onkey(move_up, "Up")
win.onkey(move_down, "Down")
win.onkey(submit, "space")

# Start the quiz
show_question()
win.mainloop()
