import turtle

# Window setup
win = turtle.Screen()
win.title("Pong - Python Portfolio Project")
win.bgcolor("#1a1a2e")
win.setup(width=800, height=600)
win.tracer(0)  # Turn off auto-updates for smooth animation

# Draw dashed center line
net = turtle.Turtle()
net.speed(0)
net.color("#334155")
net.penup()
net.goto(0, 290)
net.setheading(270)  # Point downward
net.pensize(3)

for _ in range(15):
    net.pendown()
    net.forward(20)
    net.penup()
    net.forward(20)
net.hideturtle()

# Left paddle (Cyan)
left_paddle = turtle.Turtle()
left_paddle.speed(0)
left_paddle.shape("square")
left_paddle.color("#00f5d4")
left_paddle.shapesize(stretch_wid=5, stretch_len=1)
left_paddle.penup()
left_paddle.goto(-350, 0)

# Right paddle (Coral/Orange)
right_paddle = turtle.Turtle()
right_paddle.speed(0)
right_paddle.shape("square")
right_paddle.color("#ff6b6b")
right_paddle.shapesize(stretch_wid=5, stretch_len=1)
right_paddle.penup()
right_paddle.goto(350, 0)

# Ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("#ffe66d")  # Bright yellow for high contrast
ball.penup()
ball.goto(0, 0)
ball.dx = 0.15  # Horizontal speed (tweak higher/lower if needed)
ball.dy = 0.15  # Vertical speed

# Scoreboard
left_score = 0
right_score = 0

pen = turtle.Turtle()
pen.speed(0)
pen.color("#f8fafc")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("0  |  0", align="center", font=("Courier", 24, "bold"))

# Paddle movement functions
def left_up():
    y = left_paddle.ycor()
    if y < 250:
        left_paddle.sety(y + 20)

def left_down():
    y = left_paddle.ycor()
    if y > -250:
        left_paddle.sety(y - 20)

def right_up():
    y = right_paddle.ycor()
    if y < 250:
        right_paddle.sety(y + 20)

def right_down():
    y = right_paddle.ycor()
    if y > -250:
        right_paddle.sety(y - 20)

# Keyboard bindings
win.listen()
win.onkeypress(left_up, "w")
win.onkeypress(left_down, "s")
win.onkeypress(right_up, "Up")
win.onkeypress(right_down, "Down")

# Keep window open for testing
# Temporary game loop to test paddles
# Main game loop 
while True:
    win.update()

    # Move the ball 
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Top and bottom wall bounce 
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1

    # Right wall (Left player scores)
    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1
        left_score += 1
        pen.clear()
        pen.write(f"{left_score}  |  {right_score}", align="center", font=("Courier", 24, "bold"))

    # Left wall (Right player scores)
    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1
        right_score += 1
        pen.clear()
        pen.write(f"{left_score}  |  {right_score}", align="center", font=("Courier", 24, "bold"))

    # Paddle collisions
    if (340 < ball.xcor() < 350) and (right_paddle.ycor() -50 < ball.ycor() < right_paddle.ycor() + 50):
        ball.setx(340)
        ball.dx *= -1

    if (-350 < ball.xcor() < -340) and (left_paddle.ycor() -50 < ball.ycor() < left_paddle.ycor() + 50):
        ball.setx(-340)
        ball.dx *= -1