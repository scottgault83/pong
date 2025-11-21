import turtle
import random

# Set up the game window
window = turtle.Screen()
window.title("Pong Game")
window.setup(width=800, height=600)
window.bgcolor("black")
window.tracer(0)  # Turn off automatic screen updates

# Game variables
score_player = 0
score_ai = 0

# Paddle class
class Paddle:
    def __init__(self, x):
        self.paddle = turtle.Turtle()
        self.paddle.speed(0)
        self.paddle.shape("square")
        self.paddle.color("white")
        self.paddle.shapesize(stretch_wid=1, stretch_len=8)
        self.paddle.penup()
        self.paddle.goto(x, 0)

    def move_up(self):
        y = self.paddle.ycor()
        if y < 250:
            self.paddle.sety(y + 20)

    def move_down(self):
        y = self.paddle.ycor()
        if y > -250:
            self.paddle.sety(y - 20)

    def get_position(self):
        return self.paddle.xcor(), self.paddle.ycor()

# Ball class
class Ball:
    def __init__(self):
        self.ball = turtle.Turtle()
        self.ball.speed(0)
        self.ball.shape("circle")
        self.ball.color("white")
        self.ball.penup()
        self.ball.goto(0, 0)
        self.dx = 2
        self.dy = 2

    def move(self):
        self.ball.setx(self.ball.xcor() + self.dx)
        self.ball.sety(self.ball.ycor() + self.dy)

    def bounce_y(self):
        self.dy = -self.dy

    def bounce_x(self):
        self.dx = -self.dx

    def reset(self):
        self.ball.goto(0, 0)
        self.dx = random.choice([-2, 2])
        self.dy = random.choice([-2, 2])

    def get_position(self):
        return self.ball.xcor(), self.ball.ycor()

# Score display
score_display = turtle.Turtle()
score_display.speed(0)
score_display.color("white")
score_display.penup()
score_display.hideturtle()
score_display.goto(0, 260)

# Create game objects
player_paddle = Paddle(-350)
ai_paddle = Paddle(350)
ball = Ball()

# Keyboard controls
window.listen()
window.onkey(player_paddle.move_up, "Up")
window.onkey(player_paddle.move_down, "Down")

# Game loop
running = True
while running:
    window.update()

    # Move ball
    ball.move()

    # Bounce off top and bottom walls
    if ball.ball.ycor() > 290 or ball.ball.ycor() < -290:
        ball.bounce_y()

    # Check collision with paddles
    ball_x, ball_y = ball.get_position()
    player_x, player_y = player_paddle.get_position()
    ai_x, ai_y = ai_paddle.get_position()

    # Player paddle collision
    if (ball_x < player_x + 20 and ball_x > player_x - 20 and
        ball_y < player_y + 50 and ball_y > player_y - 50):
        ball.bounce_x()
        ball.ball.setx(player_x + 20)

    # AI paddle collision
    if (ball_x < ai_x + 20 and ball_x > ai_x - 20 and
        ball_y < ai_y + 50 and ball_y > ai_y - 50):
        ball.bounce_x()
        ball.ball.setx(ai_x - 20)

    # AI movement (simple AI - follow the ball)
    if ball_y > ai_y + 10:
        ai_paddle.move_up()
    elif ball_y < ai_y - 10:
        ai_paddle.move_down()

    # Score tracking - ball goes out of bounds
    if ball_x > 400:
        score_player += 1
        ball.reset()
    elif ball_x < -400:
        score_ai += 1
        ball.reset()

    # Update score display
    score_display.clear()
    score_display.write(f"Player: {score_player}  AI: {score_ai}",
                       align="center", font=("Arial", 24, "normal"))

window.mainloop()
