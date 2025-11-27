
import turtle
screen = turtle.Screen()
screen.bgcolor("black")

sierpinski = turtle.Turtle()
sierpinski.speed(0)
sierpinski.color("white")

def draw_triangle(t, length):
    for i in range(3):
        t.forward(length)
        t.left(120)

# Recursive function to create Sierpinski Triangle

def sierpinski_triangle(t, length, depth):
    if depth == 0:
        draw_triangle(t, length)
    else:
        sierpinski_triangle(t, length / 2, depth - 1)
        t.forward(length / 2)
        sierpinski_triangle(t, length / 2, depth - 1)
        t.backward(length / 2)
        t.left(60)
        t.forward(length / 2)
        t.right(60)
        sierpinski_triangle(t, length / 2, depth - 1)
        t.left(60)
        t.backward(length / 2)
        t.right(60)

sierpinski.penup()
sierpinski.goto(-200, -150)
sierpinski.pendown()
sierpinski_triangle(sierpinski, 400, 5)

turtle.done()
