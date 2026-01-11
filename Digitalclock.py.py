import datetime as dt
import turtle
# CYBERPUNK COLORS
BG_TOP = "#2b0048"
BG_BOTTOM = "#0a0018"
NEON_CYAN = "#00eaff"
NEON_PINK = "#ff0080"
# SCREEN SETUP
screen = turtle.Screen()
screen.title("Cyberpunk Digital Clock")
screen.setup(width=600, height=300)
screen.bgcolor(BG_BOTTOM)
screen.tracer(False)
# FIXED GRADIENT BACKGROUND
grad = turtle.Turtle()
grad.hideturtle()
grad.penup()
grad.goto(-300, 150)
grad.pendown()
grad.speed(0)

for i in range(150):
    grad.color("#2b0048")
    grad.forward(600)
    grad.right(90)
    grad.forward(2)
    grad.right(90)
    grad.forward(600)
    grad.left(90)
    grad.forward(2)
    grad.left(90)

screen.tracer(True)
# NEON RECTANGLE

box = turtle.Turtle()
box.hideturtle()
box.pensize(4)
box.color(NEON_PINK)
box.penup()
box.goto(-220, 60)
box.pendown()

for _ in range(2):
    box.forward(440)
    box.right(90)
    box.forward(120)
    box.right(90)

# TIME TEXT (fixed, no movement)

txt = turtle.Turtle()
txt.hideturtle()
txt.penup()
txt.color(NEON_CYAN)

def write_time(time_str):
    txt.clear()
    txt.goto(0, -5)
    txt.color(NEON_CYAN)
    txt.write(time_str, align="center", font=("Arial", 42, "bold"))

# ROBOT SCANNER

robot = turtle.Turtle()
robot.hideturtle()
robot.shape("circle")
robot.shapesize(0.6)
robot.color(NEON_CYAN)
robot.penup()
robot.goto(-220, -20)
robot.showturtle()

direction = 1  # 1 → right, -1 → left


def move_robot():
    global direction
    x = robot.xcor()

    # Move robot back and forth inside the rectangle
    if x > 220:
        direction = -1
    if x < -220:
        direction = 1

    robot.setx(x + direction * 4)
    screen.update()
    screen.ontimer(move_robot, 20)  # smoother animation

# TIME UPDATE
def update_time():
    now = dt.datetime.now()
    time_str = f"{now.hour:02d}:{now.minute:02d}:{now.second:02d}"
    write_time(time_str)
    screen.update()
    screen.ontimer(update_time, 1000)

# START EVERYTHING

move_robot()
update_time()

turtle.done()