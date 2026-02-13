from turtle import*
import random
#SETUP
shape("turtle")
Screen().bgpic("v2.gif")
color("white")
pensize(3)
speed(400)
setup(900,900)
penup()
goto(-200,200)
pendown()
#snowflakes
def snowflake(size):
    # horizontal line
    forward(size)
    backward(size*2)
    forward(size)

    #right diagonal line
    left(60)
    forward(size)
    backward(size*2)
    forward(size)

    #left diagonal line
    left(60)
    forward(size)
    backward(size*2)
    forward(size)

for i in range(50):
    # random color
    color(random.choice(["white"]))
    # random position
    penup()
    goto(random.randint(-400,400),random.randint(-400,400))
    pendown()
    # random size and pen size
    pensize(random.randint(1,5))
    snowflake(random.randint(10,50))







done()