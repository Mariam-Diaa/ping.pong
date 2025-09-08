import turtle

# Setup window
window = turtle.Screen()
window.title("Ping Pong Game BY Mariam Haider")
window.setup(width=800, height=600)
window.tracer(0)
window.bgcolor(.1, .1, .1)

# Create the ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.shapesize(stretch_len=1, stretch_wid=1)
ball.goto(x=0, y=0)
ball.penup()
ball_dx, ball_dy = 1, 1
ball_speed = .5

# Create center line
center_line = turtle.Turtle()
center_line.speed(0)
center_line.shape("square")
center_line.color("white")
center_line.shapesize(stretch_len=.1, stretch_wid=25)
center_line.penup()
center_line.goto(0, 0)

# Create player 1 (left paddle)
player1 = turtle.Turtle()
player1.speed(0)
player1.shape("square")
player1.shapesize(stretch_len=1, stretch_wid=5)
player1.color("blue")
player1.penup()
player1.goto(x=-350, y=0)

# Create player 2 (right paddle)
player2 = turtle.Turtle()
player2.speed(0)
player2.shape("square")
player2.shapesize(stretch_len=1, stretch_wid=5)
player2.color("red")
player2.penup()
player2.goto(x=350, y=0)

# Create score display
score = turtle.Turtle()
score.speed(0)
score.shape("square")
score.color("white")
score.penup()
score.goto(x=0, y=260)
score.write("Player 1: 0  Player 2: 0", align="center", font=("Courier", 14, "normal"))
score.hideturtle()
p1_score, p2_score = 0, 0

players_speed = 20

# Player movement functions
def p1_move_up():
    y = player1.ycor()
    if y < 250:  # Limit movement to screen boundaries
        player1.sety(y + players_speed)

def p1_move_down():
    y = player1.ycor()
    if y > -240:  # Limit movement to screen boundaries
        player1.sety(y - players_speed)

def p2_move_up():
    y = player2.ycor()
    if y < 250:  # Limit movement to screen boundaries
        player2.sety(y + players_speed)

def p2_move_down():
    y = player2.ycor()
    if y > -240:  # Limit movement to screen boundaries
        player2.sety(y - players_speed)

# Keyboard bindings
window.listen()
window.onkeypress(p1_move_up, "w")
window.onkeypress(p1_move_down, "s")
window.onkeypress(p2_move_up, "Up")
window.onkeypress(p2_move_down, "Down")

# Main game loop
while True:
    window.update()
    
    # Move the ball
    ball.setx(ball.xcor() + (ball_dx * ball_speed))
    ball.sety(ball.ycor() + (ball_dy * ball_speed))
    
    # Top and bottom border collision
    if ball.ycor() > 290:
        ball.sety(290)
        ball_dy *= -1
    
    if ball.ycor() < -290:
        ball.sety(-290)
        ball_dy *= -1
    
    # Left and right border collision (scoring)
    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball_dx *= -1
        p1_score += 1
        score.clear()
        score.write(f"Player 1: {p1_score}  Player 2: {p2_score}", align="center", font=("Courier", 14, "normal"))
    
    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball_dx *= -1
        p2_score += 1
        score.clear()
        score.write(f"Player 1: {p1_score}  Player 2: {p2_score}", align="center", font=("Courier", 14, "normal"))
    
    # Paddle collisions
    # Player 1 (left paddle) collision
    if (ball.xcor() < -340 and ball.xcor() > -350 and 
        ball.ycor() < player1.ycor() + 50 and ball.ycor() > player1.ycor() - 50):
        ball.setx(-340)
        ball_dx *= -1
    
    # Player 2 (right paddle) collision
    if (ball.xcor() > 340 and ball.xcor() < 350 and 
        ball.ycor() < player2.ycor() + 50 and ball.ycor() > player2.ycor() - 50):
        ball.setx(340)
        ball_dx *= -1