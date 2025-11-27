import turtle

turtle.speed(0)  # Fastest drawing speed
#  turtle.penup() lifts the pen to avoid drawing lines as the turtle moves.
turtle.pendown()# lowers the pen so the turtle will start drawing from this position.
turtle.penup()
turtle.setposition(-50, 50)  # Starting position
turtle.pendown()

for i in range(196):
    turtle.color("red")
    turtle.forward(200)
    turtle.left(180)
    turtle.right(13)
    turtle.color("black")
    turtle.forward(100)
    turtle.left(90)

turtle.penup()
turtle.setposition(-19, 15)
turtle.pendown()

for i in range(120):
    turtle.forward(45)
    turtle.left(99)

turtle.penup()
turtle.forward(195)
turtle.right(170)
turtle.forward(100)  
#turtle.done()


